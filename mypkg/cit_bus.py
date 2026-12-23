from datetime import datetime
import json
import os
from typing import Dict, List, Optional, Tuple
from zoneinfo import ZoneInfo

from ament_index_python.packages import get_package_share_directory
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger


def get_day_type(dt: datetime) -> str:
    """Return day type key ('weekday', 'saturday', or 'sunday')."""
    weekday = dt.weekday()  # 0=Mon ... 5=Sat, 6=Sun
    if weekday < 5:
        return 'weekday'
    if weekday == 5:
        return 'saturday'
    return 'sunday'


def find_next_bus(
    now: datetime,
    route: str,
    timetable: Dict[str, Dict[str, List[str]]],
) -> Tuple[Optional[str], Optional[int], str]:
    """Find the next departing bus for the given time and route.

    Returns:
        Tuple of (departure_time_str, minutes_until_departure, status_reason).
        If no bus is available, departure_time_str and minutes_until_departure are None.
    """
    day_type = get_day_type(now)
    times = timetable.get(day_type, {}).get(route, [])

    if not times:
        return None, None, f'{day_type} は運休または登録されたダイヤがありません。'

    now_minutes = now.hour * 60 + now.minute

    for time_str in times:
        hour, minute = map(int, time_str.split(':'))
        bus_minutes = hour * 60 + minute
        if bus_minutes >= now_minutes:
            diff = bus_minutes - now_minutes
            return time_str, diff, 'ok'

    return None, None, '本日の運行は終了しました。'


def load_timetable(file_path: str) -> Dict[str, Dict[str, List[str]]]:
    """Load timetable JSON from the given file path."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


class CitBusServiceNode(Node):
    """ROS 2 service node returning the next CIT shuttle bus departure time."""

    def __init__(self):
        super().__init__('cit_bus_service_node')

        default_path = os.path.join(
            get_package_share_directory('cit_bus_ros2'),
            'data',
            'timetable.json',
        )
        self.declare_parameter('timetable_path', default_path)
        self.declare_parameter('timezone', 'Asia/Tokyo')

        timetable_path = self.get_parameter('timetable_path').value
        self.tz_name = self.get_parameter('timezone').value
        self.timetable = load_timetable(timetable_path)

        self.srv_tsudanuma = self.create_service(
            Trigger,
            'cit_bus/from_tsudanuma',
            self.handle_from_tsudanuma,
        )
        self.srv_shin_narashino = self.create_service(
            Trigger,
            'cit_bus/from_shin_narashino',
            self.handle_from_shin_narashino,
        )

        self.get_logger().info(f'Loaded timetable from {timetable_path}')
        self.get_logger().info('CIT Bus Service Node is ready.')

    def _build_response(self, route: str, label: str, response: Trigger.Response):
        now = datetime.now(ZoneInfo(self.tz_name))
        next_time, minutes_left, reason = find_next_bus(now, route, self.timetable)

        current_str = now.strftime('%Y-%m-%d %H:%M')
        if next_time is not None:
            response.success = True
            response.message = (
                f'[{current_str}] 次のバス（{label}）は '
                f'{next_time} 発です（あと {minutes_left} 分）。'
            )
        else:
            response.success = False
            response.message = f'[{current_str}] {label}: {reason}'

        return response

    def handle_from_tsudanuma(self, request, response):
        """Handle request for the next bus departing from Tsudanuma campus."""
        return self._build_response(
            'tsudanuma_to_shin_narashino',
            '津田沼 → 新習志野',
            response,
        )

    def handle_from_shin_narashino(self, request, response):
        """Handle request for the next bus departing from Shin-Narashino campus."""
        return self._build_response(
            'shin_narashino_to_tsudanuma',
            '新習志野 → 津田沼',
            response,
        )


def main(args=None):
    rclpy.init(args=args)
    node = CitBusServiceNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
