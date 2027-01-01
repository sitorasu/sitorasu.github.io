---
date: '2026-12-31T15:54:00+09:00'
draft: true
title: 'VRChatのアバターでBeat Saberをプレイする動画を撮る方法'
---

YouTubeやXでBeat Saberの動画を検索するとVRChatのアバターでプレイしているのを見かけます。こういった動画では多くの場合Beat SaberにModを入れてアバターの表示やカメラの設定を行っています。

自分もやってみたくて方法を調べたのですが、Webを探すと様々な方法があってどれが手っ取り早いのかわからないという問題があります。また、前提となるModの基本知識までは触れられていないことが多く、全くの初心者からすると少しハードルが高いと思います。

そこでこの記事ではBeat SaberのModに関する知識を持たないVRChatterに向けて、VRChatのアバターでBeat Saberをプレイする動画を撮る手っ取り早い方法を紹介します。

この記事を読むことで以下のような動画を撮れるようになります。フルトラでやってますが3点でもOKです。

{{< x user="s1torasu" id="2134705228205400337" >}}

## 前提条件

以下をすべて満たしていることを前提とします。

- Windows 11を使用している
- PCVRでVRChatをフルトラまたは3点で遊べている
- VRChatにアバターをアップロードして正常に使えている
- PCVRでBeat SaberをModなしで遊べている
- Beat Saberのバージョンは1.47.0、1.44.1、1.40.8のいずれかである（以降では現時点で最新の1.47.0を使用します）

上記を満たしていればOKだと思いますが、使用デバイスやPCVR接続方法によって違いがあるかもしれないので、筆者が動作確認した環境を以下に載せておきます。

- HMD: Quest3
- PCVR接続方法: Virtual Desktop
- トラッカー: VIVEトラッカー3.0

## 全体像

初めに全体像を以下に示します。


作業の流れは以下のようになります。

1. BSManagerをインストールする
2. Modインストール用のBeat Saberをインストールする
3. 必要なModをBeat Saberにインストールする
4. アバターを変換しBeat Saberに取り込む
5. Beat Saberでアバターを読み込む
6. カメラを設定する
7. 動画を撮影する

以降はこの流れに沿って詳細を説明していきます。

## BSManagerをインストールする

BSManagerはBeat Saber本体とModを一元管理するソフトウェアです。これにより一台のPCに複数のバージョンのBeat Saberをインストールし、それぞれに対して異なるModをインストールするといったことが簡単にできるようになります。

以下のページのDownload BSManagerからダウンロードしたインストーラーを実行してBSManagerをインストールしてください。

[BSManager](https://www.bsmanager.io/)

インストール後、BSManagerを起動すると管理フォルダをどこにするか聞かれます。BSManagerからインストールしたBeat Saberはここで選んだフォルダに格納されるのでそのつもりで選んでください。

## Modインストール用のBeat Saberをインストールする

続いてBSManagerからModインストール用のBeat Saberをインストールします。SteamからインストールしたBeat Saberがすでに左サイドバーに表示されていると思いますが、これは触らずに残しておきます。

BSManagerからBeat SaberをインストールするにはStaemにログインしておく必要があります。設定からSteamにログインしてください。ID・パスワードを入力後に聞かれるコードはSteamに登録したメールアドレスに届いています。

Steamにログインできたら、左サイドバー下部の＋を押してBeat Saber 1.47.0をインストールしてください。

## 必要なModをBeat Saberにインストールする

インストールしたBeat Saberに必要なModをインストールしていきます。

まずModsタブを開いてInstall or updateを押します。これで他のModが動作するために必要な基本の部品が入ります。

次に以下のModをインストールします。これらのModはBSManagerからはインストールできないので手動でインストールします。

| Mod名           | 用途                               |
| -------------- | -------------------------------- |
| NegishioAvatar | VRChatのアバターをBeat Saber内に表示する     |
| CameraPlus     | Beat Saberのウインドウに任意の視点からの映像を表示する |

NegishioAvatarは以下のリンクから入手し、zipの中の1.47.0というフォルダの中身をBeat Saberのインストール先に上書きコピーしてください。Beat Saberのインストール先はBSManagerの歯車マークから開けます。

[ビートセイバー用アバター表示mod α版！ - ねぎしおのしおしおショップ - BOOTH](https://negishioshio.booth.pm/items/9411464)

CameraPlusは以下のリンクからBeat Saber 1.47.0用の最新版をダウンロードし、zipの中に入っているファイルをBeat Saberのインストール先にコピーしてください。

[Releases · Snow1226/CameraPlus](https://github.com/Snow1226/CameraPlus/releases)

ここまでできたらFCPC modeにチェックを入れLaunchを押してBeat Saberを起動します。FCPC modeにチェックを入れることでデスクトップモードで起動するようになるのでゴーグルをかぶる必要はありません。ここでBeat Saberを起動する目的は起動時に作られるフォルダを次の工程で参照するためなので、起動したらすぐに出口マークを押してゲームを終了してください。

## アバターを変換しBeat Saberに取り込む

次はUnityでの作業になります。まずVRChatのアバターが入っているUnityプロジェクトを開いてください。

開けたら、以下のリンクからNegishioAvatarExporterをダウンロードしてください（さっきと同じリンクです）。

[ビートセイバー用アバター表示mod α版！ - ねぎしおのしおしおショップ - BOOTH](https://negishioshio.booth.pm/items/9411464)

ダウンロードできたらzipの中身をUnityプロジェクトのPackagesフォルダの中にコピーしてください。

コピーできたら、以下の手順でアバターを変換してください。

1. 使いたいアバターをシーンに置く
2. シーンに置いたアバターを右クリックし、NegishioAvatarExporterのウインドウを開く
3. 保存先をModインストール用Beat Saberのインストール先の`User_Data\NegishioAvatar\Avatars`とする
4. エクスポートをクリックする

Unityのコンソールにエラーが出てなければ変換成功です。Modular AvatarやAAO: Avatar Optimizerなどの非破壊系ツールがあっても変換できます（すごい）。私が普段使いしているアバターはすべて問題なく変換できました。

## Beat Saberでアバターを読み込む

1. フルトラかつVirtual Desktopを使っている人はタスクトレイからVirtual Desktop Streamerを開いてOpenXR RuntimeをSteam VRに設定する。これをしないとBeat Saber内でトラッカーが認識されない
2. ゴーグルを被ってPCに接続する（フルトラの人は普段通りフルトラの用意も済ませる）
3. ゴーグルからデスクトップを操作してBSManagerからModインストール用Beat Saberを起動する（さっきチェックを入れたFCPCモードのチェックを外すのをお忘れなく）
4. 左側にModの設定が表示されているので、NegishioAvatarの設定を開く
5. キャリブレーションを行う
6. ミラーでアバターが自分の動きと合っていれば成功

他にもいろいろ設定項目があるのでいじってみると楽しいです。なんとVRChatのExpressionメニューまで動いているようです（すごすぎる）。

## カメラを設定する

動画を撮るにはBeat SaberのウインドウをOBSなどでキャプチャすることになるのですが、今のままだとゴーグルからの視点が表示されているためアバターの姿が見えません。これを好きな視点からの映像にするためにCameraPlusの設定をしていきます。

ゴーグルを被ったままの作業になるのですが、デスクトップでBeat Saberのウインドウの内部を右クリックするとカメラの設定が出てくるので、いい感じに設定してください。Beat Saberのゲーム内に戻るとカメラが現在の位置に「居る」ので、コントローラーを向けてトリガーを押すことでVR空間内でカメラを動かすこともできます。

冒頭の動画と同じ画面構成にしたい場合は以下のファイルを使ってください。

## 動画を撮影する

Beat SaberのウインドウをOBSなどでキャプチャするだけです。おまけで、Beat Saber 1.47.0かつOBSの場合は曲の開始・終了に合わせて自動で録画を開始・終了する手段があるので紹介します。

BSManagerでの作業

1. Modsタブを開く
2. OBSControlにチェックをいれる
3. Install or updateを押す

OBSでの作業

1. OBSを起動する
2. Tools > Web Socket Server Settingsを開く
3. Enable Web Socket Serverにチェックを入れる
4. Show Connect Infoを押す
5. 表示された情報をメモする

Beat Saberでの作業

1. OBSControlの設定を開く
2. メモした情報を入力する
3. 自動録画をオンにする

## まとめ

VRChatのアバターでBeat Saberをプレイする動画を撮る方法を、Modに詳しくない人でもわかるように紹介しました。自分が調べた限りではこの方法が一番簡単だと思います。というかこれだけ簡単なのはNegishioAvatarが一番面倒な部分を引き受けてくれているおかげなので本当に感謝しています。いいと思った人はぜひNegishioAvatarのBOOTHリンクから作者を支援してください。
