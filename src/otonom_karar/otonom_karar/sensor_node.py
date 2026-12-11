"""Arac hizini ve engel mesafesini iki ayri topic'e yayinlayan sensor node'u."""

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class SensorNode(Node):
    """/arac_hizi ve /engel_mesafesi topic'lerine saniyede bir veri yayinlar."""

    def __init__(self):
        super().__init__('sensor_node')
        self.hiz_pub = self.create_publisher(Float32, '/arac_hizi', 10)
        self.engel_pub = self.create_publisher(Float32, '/engel_mesafesi', 10)
        self.timer = self.create_timer(1.0, self.veri_yayinla)

    def veri_yayinla(self):
        hiz_msg = Float32()
        engel_msg = Float32()

        hiz_msg.data = round(random.uniform(0.0, 100.0), 1)
        engel_msg.data = round(random.uniform(1.0, 30.0), 1)

        self.hiz_pub.publish(hiz_msg)
        self.engel_pub.publish(engel_msg)

        self.get_logger().info(
            f'Sensor verisi -> Hiz: {hiz_msg.data:.1f} km/s | Engel: {engel_msg.data:.1f} m'
        )


def main(args=None):
    rclpy.init(args=args)
    node = SensorNode()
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
