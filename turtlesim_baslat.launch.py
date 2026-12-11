"""Turtlesim simulasyonu ve klavye kontrolunu tek seferde baslatan ROS 2 launch dosyasi."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """turtlesim_node ve turtle_teleop_key dugumlerini ayni anda baslatir."""
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim',
            output='screen',
        ),
        Node(
            package='turtlesim',
            executable='turtle_teleop_key',
            name='teleop_turtle',
            # Klavye girdisi aktif bir terminal penceresi gerektirdigi icin ayri terminalde acar.
            prefix='gnome-terminal --wait --',
            output='screen',
        ),
    ])
