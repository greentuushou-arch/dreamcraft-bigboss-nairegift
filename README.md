# ドリームクラフト＆ビッグボス 名入れギフト特集ページ

楽天市場「ドリームクラフト＆ビッグボス」の名入れギフト（お酒・雑貨カテゴリー）を
編集・分類して構成した特集ページです。

- 公開URL: https://greentuushou-arch.github.io/dreamcraft-bigboss-nairegift/
- 商品データ: 楽天カテゴリページ（下記）から取得。価格・商品名は加工せず実データをそのまま使用し、
  酒の種類／シーン／名入れタイプは商品名テキストから自動判定して付与しています。
  - お酒: https://item.rakuten.co.jp/d-craft/c/0000001459/
  - 雑貨: https://item.rakuten.co.jp/d-craft/c/0000000102/

## 構成

- `index.html` — 公開ページ本体（1ファイル完結、CSS/JSも内包）。**直接編集しない。**
- `index_template.html` — `index.html` の元テンプレート。デザイン・コピーはこちらを編集する。
- `scripts/catalog_site.json` — ページに埋め込まれる商品カタログ（66点、テンプレート内 `__CATALOG_JSON__` に差し込まれる）。
- `scripts/overrides.py` — 各商品の表示名（`display_name`）の手動辞書。実際の商品タイトルの語のみを使用し、創作しない。
- `scripts/build_catalog.py` — カテゴリページのHTML（`scripts/raw/*.html`、再取得が必要）から商品情報を抽出・分類し `catalog_final.json` を生成。
- `scripts/build_site_json.py` — `catalog_final.json` + `overrides.py` から `catalog_site.json`（ページ用の最終データ）を生成。
- `scripts/build.py` — `index_template.html` + `catalog_site.json` → `index.html` を組み立てる。

## FV写真を差し替える

現在ヘッダー(FV)は写真なしのプレースホルダー表示です。写真が決まったら：

1. 写真を `images/fv-pc.jpg` という名前で保存する（推奨: 縦横比4:5、1000×1250px前後。正方形〜縦長ならトリミングなしで綺麗に収まります）。
2. それだけでOK（HTML側の変更は不要。ファイルが存在すれば自動的にプレースホルダーから切り替わります）。
3. スマホとPCで写真を出し分けたい場合は `index_template.html` の `<!-- ▼差し替え -->` 〜 `<!-- ▲差し替え -->` の間に
   `<picture>` タグでブレークポイント分岐を追加し、`scripts/build.py` を実行して `index.html` を再生成してください。

## 商品データを更新する手順

1. 対象カテゴリページ（上記2URL、必要ならページネーション `?p=2` `?p=3` も）を
   `curl -A "<UAヘッダー>" <URL> -o scripts/raw/xxx.html` で取得（EUC-JPエンコード）。
2. `python scripts/build_catalog.py` を実行 → `scripts/catalog_final.json` を再生成。
   - 新商品が増えた場合、`scripts/overrides.py` に `display_name` を追記しないと
     `build_site_json.py` がエラーで止まる（創作防止のための安全装置）。
3. `python scripts/build_site_json.py` を実行 → `scripts/catalog_site.json` を再生成。
4. `python scripts/build.py` を実行 → `index.html` を再生成。
5. ローカル確認: `powershell scripts/serve.ps1` → http://localhost:8781
6. コミット＆プッシュ。

## 掲載除外している商品

以下は「名入れギフト」カテゴリに含まれていたが、名入れ非対応・趣旨と無関係と判断し掲載していません
（`scripts/build_catalog.py` の `EXCLUDE_CODES` 参照）：
アウトドア用ミニテーブル／チェア一式、栓抜きの卸売りセット、マスコットキーホルダー（名入れ不可）、
名入れボールペン用の替芯単体。

## 注意

- 商品画像・価格は楽天のCDN（tshop.r10s.jp）を直接参照（ホットリンク）しています。
- 価格・在庫・仕様は変動する可能性があるため、フッターに注記を入れています。定期的な再取得を推奨します。
