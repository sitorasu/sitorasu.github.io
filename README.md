# sitorasu.github.io

sitorasuのWebサイト。Hugoで作成し、GitHub Pagesでホストしている。Hugoのテーマは[PaperMod](https://themes.gohugo.io/themes/hugo-papermod/)を使用している。

## 初期設定

```
git clone git@github.com:sitorasu/sitorasu.github.io.git
cd sitorasu.github.io
git config --local core.hooksPath .githooks
```

Git Hooksの設定はpre-commitフックでフロントマターの`date`/`lastmod`フィールドを自動更新するために必要。自動更新したくない場合は`git commit`に`-n`オプションをつけるとpre-commitフックをスキップできる。

## 記事の追加

以下のコマンドを実行し、作成された.mdファイルに記事の内容を書く。

```
# ブログの投稿の場合
hugo new content content/posts/<記事の名前>.md

# 作品の紹介の場合
hugo new content content/works/<記事の名前>.md
```

画像を含む記事の場合は記事の名前のディレクトリを作り、その中に記事の本体（`index.md`）と画像を配置する。

```
# 記事本体の作成
mkdir content/posts/<記事の名前>
hugo new content content/posts/<記事の名前>/index.md
```

```
# ディレクトリ構成
content/posts/<記事の名前>
├── image1.png
├── image2.png
└── index.md
```

画像は[Squoosh](https://squoosh.app/)などで圧縮してからリポジトリに入れること。1記事1MB以内が目安。縦横比は横が長い方が縦幅を占有しないため記事が読みやすい。

## 動作確認

以下のコマンドでローカルのWebサーバーが立ち上がり、動作を確認できる。下書きの記事を表示する場合は`-D`をつける。

```
hugo server
```

コマンド実行時に以下の警告が出るが、テーマ側の問題なので修正を待つ（[\[Bug\]: .Language variable name deprecations · Issue \#1856 · adityatelange/hugo-PaperMod](https://github.com/adityatelange/hugo-PaperMod/issues/1856)）。

```
WARN  deprecated: .Language.LanguageDirection was deprecated in Hugo v0.158.0 and will be removed in a future release. Use .Language.Direction instead.
WARN  deprecated: .Language.LanguageCode was deprecated in Hugo v0.158.0 and will be removed in a future release. Use .Language.Locale instead.
```

## Webサイトへの反映

変更をcommit/pushするとGitHub Actionsが走り自動で反映される。

## モジュール（≒テーマ）の更新

```
# アップデート
hugo mod get -u

# 不要なエントリの削除
hugo mod tidy
```

## メンテナンス

Hugoやその依存パッケージ（GoやDart-Sass）のバージョンを上げた場合は`.github/workflows/hugo.yaml`の環境変数を書き換えること。このファイルは[Host on GitHub Pages](https://gohugo.io/host-and-deploy/host-on-github-pages/)からほぼそのままコピーしてきたものなので、内容が大きく変わっている場合はファイル全体の置き換えを検討すること。

## 運用ルール

- タグは小文字で統一する。
