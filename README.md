# mypkg

# 千葉工業大学シャトルバスダイヤノード
![test](https://github.com/YO-1015/mypkg/actions/workflows/test.yml/badge.svg)

千葉工業大学の2026年度冬季期間中（2027年1月12日〜2月20日）のシャトルバスダイヤに基づき、現在時刻から次の発車時刻を返す ROS 2 サービス通信パッケージです。

## ノードとインターフェース

## `Cit_Bus_response`
現在時刻と要求された出発キャンパスをもとに、次の発車時刻を返すサービスサーバーです。

* サービス名: `next_bus`
* サービス型: `bus_msgs/srv/NextBus`

## `Cit_Bus_request`
出発キャンパスを引数に指定して、次の発車時刻を問い合わせるサービスクライアントです。

* サービス名: `next_bus`
* サービス型: `bus_msgs/srv/NextBus`

## 必要なソフトウェア
* Python 3.12
* ROS 2 Jazzy
* 依存パッケージ: `bus_msgs`（https://github.com/YO-1015/bus_msgs）

## テスト環境
* Ubuntu 24.04 (GitHub Actions: `ros:jazzy`)
* ROS 2 Jazzy

## インストールとビルド

以下のコマンドを順番に実行してビルドをします。

```bash
$ cd ~/ros2_ws/src
$ git clone https://github.com/YO-1015/bus_msgs.git
$ git clone https://github.com/YO-1015/mypkg.git
$ cd ~/ros2_ws
$ colcon build
$ source install/setup.bash
```

## 実行方法

端末で以下のコマンドを入力してサービスサーバーを起動します。

```bash
$ ros2 run mypkg cit_bus_rp
```

別の端末を開き、以下のコマンドを入力してサービスクライアントを実行します。引数には出発キャンパス(津田沼または新習志野)を指定します。

```bash
$ ros2 run mypkg cit_bus_rc 津田沼
```

##実行例

期間外(2026年12月24日)にて、引数に津田沼、新習志野、未対応のキャンパスとして東京スカイツリーを指定した場合の実行例です。

```text
$ ros2 run mypkg cit_bus_rc 津田沼
[INFO] [1798041553.677194442] [listener]: [期間外] 津田沼発の次のバス: 運休
$ ros2 run mypkg cit_bus_rc 新習志野
[INFO] [1798041567.879065583] [listener]: [期間外] 新習志野発の次のバス: 運休
$ ros2 run mypkg cit_bus_rc 東京スカイツリー
[INFO] [1798041579.267361260] [listener]: [不明] 東京スカイツリー発の次のバス: 不明なキャンパス（津田沼 または 新習志野 を指定）
```

## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Yuya Okino
