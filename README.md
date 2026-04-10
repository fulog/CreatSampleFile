# make_csv_exact.py - ダミーCSVファイル生成ツール

正確なサイズのダミーCSVファイルを生成するPythonスクリプトです。テスト環境などで特定サイズのファイルが必要な場合に便利です。

## 使い方

### 基本的な実行方法

```powershell
python make_csv_exact.py --size-mb <サイズ>
```

### オプション一覧

| オプション | 説明 | デフォルト値 |
|-----------|------|-----------|
| `--size-mb` | 生成ファイルサイズ（MB） | 50 |
| `--cols` | CSV列数 | 10 |
| `--field-len` | 各セルのバイト数 | 12 |
| `--out` | 出力ファイル名 | `dummy_{size}mb.csv` |
| `--seed` | ランダムシード（再現性用） | 1 |
| `--random` | セル内容をランダム生成（遅い） | 無指定時は'A'固定 |

## 実行例

### 1. 小容量（50MB）- 基本

```powershell
# デフォルト設定で50MBを生成
python make_csv_exact.py
```

### 2. 中容量（100MB）- カスタマイズ

```powershell
# 100MBファイルを生成（列数5、各セル20バイト）
python make_csv_exact.py --size-mb 100 --cols 5 --field-len 20
```

### 3. 大容量（200MB）- 高速生成

```powershell
# 200MBファイルを高速生成（固定データ）
python make_csv_exact.py --size-mb 200
```

### 4. ランダムデータで生成

```powershell
# 100MBでランダムデータを生成（処理は遅い）
python make_csv_exact.py --size-mb 100 --random
```

### 5. 出力ファイル名を指定

```powershell
# ファイル名を指定して生成
python make_csv_exact.py --size-mb 150 --out test_data.csv
```

### 6. ランダム性を固定（再現可能）

```powershell
# 同じシードを使用すれば同じ内容のファイルが生成される
python make_csv_exact.py --size-mb 100 --seed 42 --random
python make_csv_exact.py --size-mb 100 --seed 42 --random  # 同じ内容
```

## サイズバリエーション

よく使うサイズパターン：

```powershell
# 小：50MB
python make_csv_exact.py --size-mb 50

# 中：100MB
python make_csv_exact.py --size-mb 100

# 大：140MB
python make_csv_exact.py --size-mb 140

# 大：150MB
python make_csv_exact.py --size-mb 150

# 特大：200MB
python make_csv_exact.py --size-mb 200
```

## 出力結果

実行すると以下のように表示されます：

```
created: dummy_200mb.csv bytes: 209715200
```

ファイルサイズが指定値と正確に一致することを確認されます。

## 注意点

- `--random` フラグなしの場合は、全てのセルに `A` が詰められます（高速）
- `--random` フラグ付きの場合は、ランダムな英数字が生成されます（低速）
- 出力ファイルが同じ名前で既に存在する場合は上書きされます
- ヘッダー行には `col1, col2, col3...` が自動生成されます
