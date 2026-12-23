# mypkg

千葉工業大学の2026年度冬季期間中（2027年1月12日〜2月20日）のシャトルバスダイヤに基づき、現在時刻から次の発車時刻を返す ROS 2 サービス通信パッケージです。

## ノードとインターフェース

### `cit_bus_rp`
現在時刻と要求された出発キャンパスをもとに、次の発車時刻を返すサービスサーバーです。

* サービス名: `/next_bus`（※実際のコードのサービス名に合わせて修正してください）
* サービス型: `bus_msgs/srv/NextBus`

### `cit_bus_rc`
出発キャンパスを引数に指定して、次の発車時刻を問い合わせるサービスクライアントです。

* サービス名: `/next_bus`（※実際のコードのサービス名に合わせて修正してください）
* サービス型: `bus_msgs/srv/NextBus`

## 必要なソフトウェア
* Python 3.12
* ROS 2 Jazzy
* 依存パッケージ: `bus_msgs`（https://github.com/YO-1015/bus_msgs）

## テスト環境
* Ubuntu 24.04 (GitHub Actions: `ros:jazzy`)
* ROS 2 Jazzy

## インストールとビルド

```bash
$ cd ~/ros2_ws/src
$ git clone [https://github.com/YO-1015/bus_msgs.git](https://github.com/YO-1015/bus_msgs.git)
$ git clone [https://github.com/YO-1015/mypkg.git](https://github.com/YO-1015/mypkg.git)
$ cd ~/ros2_ws
$ colcon build
$ source install/setup.bash
