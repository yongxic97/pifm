from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='mobilesam_ros',
            executable='mobilesam_node',
            name='mobilesam_node',
            output='screen'
        )
    ])
