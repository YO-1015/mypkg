# SPDX-FileCopyrightText: 2026 Yuya Okino
# SPDX-License-Identifier: BSD-3-Clause

import sys
import rclpy
from rclpy.node import Node
from bus_msgs.srv import NextBus


def main():
    rclpy.init()
    node = Node('cit_bus_request')

    # コマンドライン引数があればそれを使い、なければ「津田沼」をデフォルトにする
    campus = sys.argv[1] if len(sys.argv) > 1 else '津田沼'

    client = node.create_client(NextBus, 'next_bus')
    while not client.wait_for_service(timeout_sec=1.0):
        node.get_logger().info('待機中...')

    req = NextBus.Request()
    req.campus = campus
    future = client.call_async(req)

    while rclpy.ok():
        rclpy.spin_once(node)
        if future.done():
            try:
                response = future.result()
            except Exception:
                node.get_logger().info('呼び出し失敗')
            else:
                node.get_logger().info(
                    f'[{response.schedule_type}] {campus}発の次のバス: {response.departure_time}'
                )
            break

    node.destroy_node()
    rclpy.shutdown()
