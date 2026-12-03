import rclpy                     #ROS 2のクライアントのためのライブラリ
from rclpy.node import Node      #ノードを実装するためのNodeクラス（クラスは第10回で）
from std_msgs.msg import Int16   #通信の型（16ビットの符号付き整数）

class Talker(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("talker") #Nodeのオブジェクトとしての初期化
        self.pub = self.create_publisher(Int16, "countup", 10)
        self.create_timer(0.5, self.cb)
        self.n = 0


    def cb(self):             #変更: コールバックをメソッドに（classの中に書く）
        msg = Int16()
        msg.data = self.n     #変更: 属性には必ずselfをつける
        self.pub.publish(msg) #変更
        self.n += 1           #変更: global nは不要

def main():
    rclpy.init()              #変更: ここで初期化
    node = Talker()           #変更: Talkerのオブジェクト
    rclpy.spin(node)          #あとは__init__が呼ばれてすべてが動き出す

