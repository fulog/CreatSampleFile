# 実行時のコード
# python make_csv_exact.py --size-mb 200


# make_csv_exact.py
import argparse
import os
import random
import string
from pathlib import Path

ALPHABET = (string.ascii_letters + string.digits).encode("ascii")

def rand_bytes(n: int, rng: random.Random) -> bytes:
    # random.choices(bytes) は int のリストになるので bytes() で戻す
    return bytes(rng.choices(ALPHABET, k=n))

def build_line(col_lens, rng: random.Random, randomize: bool) -> bytes:
    fields = []
    for ln in col_lens:
        if ln <= 0:
            fields.append(b"")
        else:
            fields.append(rand_bytes(ln, rng) if randomize else (b"A" * ln))
    return b",".join(fields) + b"\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size-mb", type=int, default=50)
    ap.add_argument("--cols", type=int, default=10)
    ap.add_argument("--field-len", type=int, default=12)
    ap.add_argument("--out", type=str, default=None)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--random", action="store_true", help="各セルをランダム生成（遅め）")
    args = ap.parse_args()

    target_size = args.size_mb * 1024 * 1024
    out = Path(args.out) if args.out else Path(f"dummy_{args.size_mb}mb.csv")

    rng = random.Random(args.seed)

    # ヘッダー（ASCII固定）
    header = (",".join([f"col{i+1}" for i in range(args.cols)]) + "\n").encode("ascii")
    header_len = len(header)
    if header_len >= target_size:
        raise ValueError("ヘッダーだけでターゲットサイズを超えています。cols を減らすか size-mb を増やしてください。")

    # 1行あたりの最小長（空フィールドでも commas + \n は必要）
    overhead = (args.cols - 1) + 1  # commas + newline
    min_line_len = overhead

    # 通常行（全フィールド field-len）の行長（ASCII想定）
    full_line_len = (args.field_len * args.cols) + overhead

    remaining = target_size - header_len
    full_rows = remaining // full_line_len
    rem = remaining % full_line_len

    # rem が小さすぎると「最終行（CSVとして成立）」が作れないので1行調整
    if rem != 0 and rem < min_line_len:
        if full_rows == 0:
            # ここに来るのは target が小さすぎるなど特殊ケース
            raise ValueError("ターゲットサイズが小さすぎてCSV行が成立しません。")
        full_rows -= 1
        rem += full_line_len

    # 最終行の列ごとの長さ配分（合計が rem-overhead になるように配る）
    last_col_lens = None
    if rem != 0:
        content = rem - overhead  # フィールドに割り当てる総バイト数
        col_lens = []
        for _ in range(args.cols):
            take = min(args.field_len, content)
            col_lens.append(take)
            content -= take
        # content がまだ残る場合は最後の列に足す（field-len を超えてもOKにするならここで吸収）
        if content > 0:
            col_lens[-1] += content
        last_col_lens = col_lens

    with open(out, "wb") as f:
        f.write(header)

        # 本体行（必要なら chunk 化してもOK。まずはシンプルに）
        col_lens_full = [args.field_len] * args.cols
        for _ in range(full_rows):
            f.write(build_line(col_lens_full, rng, args.random))

        # 最終調整行
        if last_col_lens is not None:
            f.write(build_line(last_col_lens, rng, args.random))

    actual = out.stat().st_size
    print("created:", out, "bytes:", actual)
    if actual != target_size:
        raise RuntimeError(f"サイズ不一致: expected={target_size}, actual={actual}")

if __name__ == "__main__":
    main()
