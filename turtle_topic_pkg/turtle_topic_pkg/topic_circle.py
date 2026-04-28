#!/usr/bin/env python3

import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class TopicCircle(Node):
    """Publish velocity commands so turtle1 moves in a circle."""

    def __init__(self) -> None:
        super().__init__('topic_circle')

        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.declare_parameter('linear_x', 2.0)
        self.declare_parameter('angular_z', 1.5)
        self.declare_parameter('hz', 20.0)

        self.twist = Twist()
        self.twist.linear.x = float(self.get_parameter('linear_x').value)
        self.twist.angular.z = float(self.get_parameter('angular_z').value)

        hz = float(self.get_parameter('hz').value)
        if hz <= 0.0:
            self.get_logger().warning('Parameter hz must be greater than 0. Using 20.0 Hz.')
            hz = 20.0

        self.timer = self.create_timer(1.0 / hz, self.on_timer)
        self.get_logger().info(
            'Publishing Twist to /turtle1/cmd_vel '
            f'(linear.x={self.twist.linear.x}, angular.z={self.twist.angular.z}, hz={hz})'
        )

    def on_timer(self) -> None:
        self.publisher.publish(self.twist)

    def stop_turtle(self) -> None:
        """Send zero velocity a few times before shutdown."""
        zero = Twist()
        for _ in range(3):
            self.publisher.publish(zero)
            time.sleep(0.02)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = TopicCircle()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.stop_turtle()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
