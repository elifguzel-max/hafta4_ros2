"""Hiz ve engel topic'lerini dinleyip /karar topic'ine surus karari yayinlayan node."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String

from otonom_karar.arac_fonksiyonlari import karar_ver


class KararNode(Node):
    """/arac_hizi ve /engel_mesafesi verilerini okuyup /karar sonucunu yayinlar."""

    def __init__(self):
        super().__init__('karar_node')
        self.son_hiz = None
        self.son_engel = None

        self.create_subscription(Float32, '/arac_hizi', self.hiz_callback, 10)
        self.create_subscription(Float32, '/engel_mesafesi', self.engel_callback, 10)
        self.karar_pub = self.create_publisher(String, '/karar', 10)

        self.timer = self.create_timer(1.0, self.karar_yayinla)

    def hiz_callback(self, msg):
        self.son_hiz = msg.data

    def engel_callback(self, msg):
        self.son_engel = msg.data

    def karar_yayinla(self):
        if self.son_hiz is None or self.son_engel is None:
            return

        karar = karar_ver(self.son_hiz, self.son_engel)
        karar_msg = String()
        karar_msg.data = karar
        self.karar_pub.publish(karar_msg)

        self.get_logger().info(
            f'Hiz: {self.son_hiz:.1f} km/s, Engel: {self.son_engel:.1f} m -> Karar: {karar}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = KararNode()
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
