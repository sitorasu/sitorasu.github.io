# sitorasu.github.io

sitorasuのWebサイト。Hugoで作成し、GitHub Pagesでホストしている。テーマは[PaperMod](https://themes.gohugo.io/themes/hugo-papermod/)を使用している。

## 初期設定

```
git clone git@github.com:sitorasu/sitorasu.github.io.git
cd sitorasu.github.io
git config --local core.hooksPath .githooks
```

Git Hooksの設定はpre-commitフックでフロントマターの`date`/`lastmod`フィールドを自動更新するために必要。

## モジュール（≒テーマ）の更新

```
# アップデート
hugo mod get -u

# 不要なエントリの削除
hugo mod tidy
```

## 動作確認

```
hugo server
```

ローカルでWebサーバーが立ち上がる。下書きの記事を表示する場合は`-D`をつける。

ビルド時に以下の警告が出るが、テーマ側の問題なので修正待ち（[\[Bug\]: .Language variable name deprecations · Issue \#1856 · adityatelange/hugo-PaperMod](https://github.com/adityatelange/hugo-PaperMod/issues/1856)）。

```
WARN  deprecated: .Language.LanguageDirection was deprecated in Hugo v0.158.0 and will be removed in a future release. Use .Language.Direction instead.
WARN  deprecated: .Language.LanguageCode was deprecated in Hugo v0.158.0 and will be removed in a future release. Use .Language.Locale instead.
```
