#!/usr/bin/env python3

import argparse
import sys
from typing import Optional

import rclpy
from rclpy.client import Client
from rclpy.node import Node
from rclpy.utilities import remove_ros_args
from std_srvs.srv import Empty
from turtlesim.srv import SetPen, Spawn


class TurtleServices(Node):
    """Call turtlesim services: /clear, /spawn, and /turtle1/set_pen."""

    def __init__(self) -> None:
        super().__init__('turtle_services')
        self.clear_client = self.create_client(Empty, '/clear')
        self.spawn_client = self.create_client(Spawn, '/spawn')
        self.pen_client = self.create_client(SetPen, '/turtle1/set_pen')

    def wait_for(self, client: Client, service_name: str, timeout_sec: float = 3.0) -> bool:
        ok = client.wait_for_service(timeout_sec=timeout_sec)
        if not ok:
            self.get_logger().error(f'Service not available: {service_name}')
        return ok

    def _spin_until_done(self, future, action_name: str):
        rclpy.spin_until_future_complete(self, future)
        if future.exception() is not None:
            self.get_logger().error(f'{action_name} failed: {future.exception()}')
            return None
        return future.result()

    def clear(self) -> None:
        if not self.wait_for(self.clear_client, '/clear'):
            return

        request = Empty.Request()
        future = self.clear_client.call_async(request)
        response = self._spin_until_done(future, 'clear')
        if response is not None:
            self.get_logger().info('Cleared screen')

    def set_pen(self, r: int = 255, g: int = 0, b: int = 0, width: int = 5, off: int = 0) -> None:
        if not self.wait_for(self.pen_client, '/turtle1/set_pen'):
            return

        request = SetPen.Request()
        request.r = int(r)
        request.g = int(g)
        request.b = int(b)
        request.width = int(width)
        request.off = int(off)

        future = self.pen_client.call_async(request)
        response = self._spin_until_done(future, 'set_pen')
        if response is not None:
            self.get_logger().info(f'Set pen: rgb=({r}, {g}, {b}), width={width}, off={off}')

    def spawn(self, x: float = 2.0, y: float = 2.0, theta: float = 0.0, name: str = 'turtle2') -> Optional[str]:
        if not self.wait_for(self.spawn_client, '/spawn'):
            return None

        request = Spawn.Request()
        request.x = float(x)
        request.y = float(y)
        request.theta = float(theta)
        request.name = str(name)

        future = self.spawn_client.call_async(request)
        response = self._spin_until_done(future, 'spawn')
        if response is None:
            return None

        self.get_logger().info(f'Spawned turtle: {response.name}')
        return response.name


def parse_user_args() -> argparse.Namespace:
    # remove ROS-specific arguments such as "--ros-args" before argparse handles user flags
    argv = remove_ros_args(args=sys.argv)[1:]

    parser = argparse.ArgumentParser(
        description='Turtlesim service demo: call /clear, /spawn, and /turtle1/set_pen.'
    )
    parser.add_argument('--demo', action='store_true', help='Run set_pen and spawn demo sequence.')
    parser.add_argument('--clear', action='store_true', help='Call /clear to erase the screen.')
    parser.add_argument(
        '--pen',
        nargs=5,
        metavar=('R', 'G', 'B', 'WIDTH', 'OFF'),
        type=int,
        help='Call /turtle1/set_pen. Example: --pen 255 0 0 5 0',
    )
    parser.add_argument(
        '--spawn',
        nargs=4,
        metavar=('X', 'Y', 'THETA', 'NAME'),
        help='Call /spawn. Example: --spawn 3.0 3.0 0.0 turtle2',
    )
    return parser.parse_args(argv)


def main(args=None) -> None:
    user_args = parse_user_args()

    rclpy.init(args=args)
    node = TurtleServices()

    try:
        has_custom_action = user_args.clear or user_args.pen is not None or user_args.spawn is not None

        if user_args.demo or not has_custom_action:
            node.set_pen(r=0, g=128, b=255, width=4, off=0)
            node.spawn(x=3.0, y=3.0, theta=0.0, name='turtle2')
        else:
            if user_args.clear:
                node.clear()
            if user_args.pen is not None:
                node.set_pen(*user_args.pen)
            if user_args.spawn is not None:
                x, y, theta, name = user_args.spawn
                node.spawn(float(x), float(y), float(theta), name)

    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
