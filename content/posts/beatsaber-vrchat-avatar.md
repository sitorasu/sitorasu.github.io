---
date: '2026-12-27T14:01:07Z'
draft: true
title: 'VRChatのアバターでBeat Saberをプレイする動画を撮る方法'
---

YouTubeやXでBeat Saberの動画を検索するとVRChatのアバターでプレイしているのを見かけます。こういった動画では多くの場合Beat SaberにModを入れてアバターを表示しています。

同じようなことをしたいと思いやり方を調べたのですが、Beat SaberのModはそこそこ歴史があり、これまでModに触れてこなかったただのVRChatterからすると、最新のまとまった情報を見つけるのが難しいように思います。

そこでこの記事ではBeat SaberのModに関する知識を持たないVRChatterに向けて、VRChatのアバターでBeat Saberをプレイする動画を撮る方法を紹介します。方法はいろいろありますが、現時点で最新のBeat Saber 1.47.0で動作する、あまり手間のかからない方法を選んだつもりです。

この記事を読むことで以下のような動画を撮れるようになります。フルトラでやってますが3点でもOKです。

{{< x user="s1torasu" id="2134705228205400337" >}}

## 前提条件

以下をすべて満たしていることを前提とします。

- Windows 11を使用している
- PCVRでVRChatをフルトラまたは3点で遊べている
- VRChatにアバターをアップロードして正常に使えている
- PCVRでBeat SaberをModなしで遊べている
- Beat Saberのバージョンは1.47.0、1.44.1、1.40.8のいずれかである（説明では1.47.0を使用します）

上記を満たしていればOKだと思いますが、使用デバイスやPCVR接続方法によって違いがあるかもしれないので、筆者が動作確認した環境を以下に載せておきます。

- HMD: Quest3
- PCVR接続方法: Virtual Desktop
- トラッカー: VIVEトラッカー3.0

## 全体像

初めに全体像を以下に示します。


作業の流れは以下のようになります。

1. BSManagerをインストールする
2. Mod導入用のBeat Saberをインストールする
3. 必要なModをBeat Saberに導入する
4. アバターを変換しBeat Saberに取り込む
5. Beat Saberでカメラを設定する
6. 動画を撮影する

以降はこの流れに沿って詳細を説明していきます。

## BSManagerをインストールする

BSManagerはBeat Saber本体とModを一元管理するソフトウェアです。BSManagerを使うことで一台のPCに複数のバージョンのBeat Saberをインストールし、それぞれに対して異なるModを導入するといったことが簡単にできるようになります。

以下のページのDownload BSManagerからダウンロードしたインストーラーを実行してBSManagerをインストールしてください。

[BSManager](https://www.bsmanager.io/)

インストール後、BSManagerを起動すると管理フォルダをどこにするか聞かれます。BSManager上でインストールしたBeat Saberはここで選んだフォルダに格納されるのでそのつもりで選んでください。

## Mod導入用のBeat Saberをインストールする

続いてBSManager上でMod導入用のBeat Saberをインストールします。SteamからインストールしたBeat Saberが左サイドバーに表示されていると思いますがこれは触らずに残しておき、Mod導入用のBeat Saberを新しくインストールします。

Beat SaberをインストールするにはBSManagerからStaemにログインしておく必要があります。設定からSteamにログインしてください。ID・パスワードを入力後に聞かれるコードはSteamのメールアドレスに届いているものです。

Steamにログインできたら、左サイドバー下部の＋を押してBeat Saber 1.47.0をインストールしてください。

## 必要なModをBeat Saberに導入する

インストールしたBeat Saber 1.47.0に必要なModを導入していきます。

まずModsタブを開いてInstall or updateを押します。これで他のModが動作するために必要な部品が入ります。

次に以下のModを導入します。

| Mod名           | 用途                               |
| -------------- | -------------------------------- |
| NegishioAvatar | VRChatのアバターをBeat Saber内に表示する     |
| CameraPlus     | Beat Saberのウインドウに任意の視点からの映像を表示する |

NegishioAvatarは以下のリンクから入手し、zipの中の1.47.0というフォルダの中身をBeat Saberのインストール先に上書きコピーしてください。今Modを入れようとしているBeat Saberのインストール先はBSManagerの歯車マークから確認できます。

[ビートセイバー用アバター表示mod α版！ - ねぎしおのしおしおショップ - BOOTH](https://negishioshio.booth.pm/items/9411464)

CameraPlusは以下のリンクからBeat Saber 1.47.0用の最新版をダウンロードし、zipの中に入っているファイルをBeat Saberのインストール先にコピーしてください。

[Releases · Snow1226/CameraPlus](https://github.com/Snow1226/CameraPlus/releases)

ここまでできたらFCPC modeにチェックを入れLaunchを押してBeat Saberを起動します。FCPC modeにチェックを入れることでデスクトップモードで起動するようになるのでゴーグルをかぶる必要はありません。ここで起動する目的は起動時に作られるフォルダを次の工程で参照するためなので、起動したらすぐに出口マークを押してゲームを終了してください。

## アバターを変換しBeat Saberに取り込む


## Beat Saberでカメラを設定する
## 動画を撮影する
