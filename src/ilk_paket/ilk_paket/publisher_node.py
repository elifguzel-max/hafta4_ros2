"""Saniyede bir String mesaji yayinlayan ilk ROS 2 publisher node'u."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MesajYayinci(Node):
    """/sohbet topic'ine saniyede bir String mesaji gonderir."""

    def __init__(self):
        super().__init__('mesaj_yayinci')
        self.publisher_ = self.create_publisher(String, '/sohbet', 10)
        self.sayac = 0
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = f'Merhaba ROS 2! Mesaj no: {self.sayac}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Yayinlandi: "{msg.data}"')
        self.sayac += 1


def main(args=None):
    rclpy.init(args=args)
    node = MesajYayinci()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
