# SPDX-FileCopyrightText: 2026 Yuya Okino
# SPDX-License-Identifier: BSD-3-Clause

from datetime import date, datetime
import rclpy
from rclpy.node import Node
from bus_msgs.srv import NextBus

# 運行期間（令和9年1月12日〜2月20日）
SERVICE_START = date(2027, 1, 12)
SERVICE_END = date(2027, 2, 20)

#時刻表データ
TIMETABLE = {
    'weekday': {
        '津田沼': [
            (9, 35), (10, 35), (11, 35), (12, 35), (13, 35),
            (14, 35), (15, 35), (16, 35), (17, 35), (18, 35),
        ],
        '新習志野': [
            (9, 15), (10, 15), (11, 15), (12, 15), (13, 15),
            (14, 15), (15, 15), (16, 15), (17, 15), (18, 15),
        ],
    },
    'holiday': {
        '津田沼': [
            (9, 0), (11, 0), (14, 0), (16, 0), (18, 0),
        ],
        '新習志野': [
            (8, 30), (10, 0), (12, 0), (15, 0), (17, 0),
        ],
    },
}

# 大学入試日（2027年2月1日〜4日、17日〜18日）＋期間中の祝日（2月11日 建国記念の日）
SPECIAL_HOLIDAYS = {
    date(2027, 2, 1),
    date(2027, 2, 2),
    date(2027, 2, 3),
    date(2027, 2, 4),
    date(2027, 2, 11),
    date(2027, 2, 17),
    date(2027, 2, 18),
}


def get_schedule_type(target_date: date) -> str:
    """日付から平日ダイヤか土日祝ダイヤかを判定する."""
    if target_date.weekday() >= 5 or target_date in SPECIAL_HOLIDAYS:
        return 'holiday'
    return 'weekday'


def find_next_bus(campus: str, now: datetime) -> tuple[str, str]:
    """出発キャンパスと現在日時から次のバス時刻とダイヤ種別を返す."""
    if campus not in ('津田沼', '新習志野'):
        return '不明なキャンパス（津田沼 または 新習志野 を指定）', '不明'

    # 運行期間外（令和9年1月12日〜2月20日以外）の判定
    if not (SERVICE_START <= now.date() <= SERVICE_END):
        return '運休', '期間外'

    sched_key = get_schedule_type(now.date())
    sched_label = '土日祝ダイヤ' if sched_key == 'holiday' else '平日ダイヤ'
    current_minutes = now.hour * 60 + now.minute

    for hour, minute in TIMETABLE[sched_key][campus]:
        if hour * 60 + minute >= current_minutes:
            return f'{hour:02d}:{minute:02d}', sched_label

    return '本日の運行は終了しました', sched_label


class BusServer(Node):
    def __init__(self):
        super().__init__('Cit_Bus_response')
        self.srv = self.create_service(NextBus, 'next_bus', self.cb)

    def cb(self, request, response):
        now = datetime.now()
        dep_time, sched_label = find_next_bus(request.campus, now)
        response.departure_time = dep_time
        response.schedule_type = sched_label
        self.get_logger().info(
            f'要求: {request.campus}発 ({now:%Y-%m-%d %H:%M}) -> 応答: {dep_time} [{sched_label}]'
        )
        return response


def main():
    rclpy.init()
    node = BusServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
