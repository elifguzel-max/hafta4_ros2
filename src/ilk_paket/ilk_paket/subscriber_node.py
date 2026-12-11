"""/sohbet topic'ini dinleyip gelen mesajlari ekrana yazan ilk ROS 2 subscriber node'u."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MesajDinleyici(Node):
    """/sohbet topic'inden gelen String mesajlarini okur ve loglar."""

    def __init__(self):
        super().__init__('mesaj_dinleyici')
        self.subscription = self.create_subscription(
            String,
            '/sohbet',
            self.listener_callback,
            10,
        )

    def listener_callback(self, msg):
        self.get_logger().info(f'Alindi: "{msg.data}"')


def main(args=None):
    rclpy.init(args=args)
    node = MesajDinleyici()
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
