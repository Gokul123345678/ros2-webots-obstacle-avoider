import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import EmitEvent, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch_ros.actions import Node
from webots_ros2_driver.webots_controller import WebotsController
from webots_ros2_driver.webots_launcher import WebotsLauncher


def generate_launch_description():
    share = get_package_share_directory('p09_webots_robot')
    webots = WebotsLauncher(world=os.path.join(share, 'worlds', 'arena.wbt'))
    driver = WebotsController(
        robot_name='webots_bot',
        parameters=[{'robot_description': os.path.join(share, 'urdf', 'webots_bot.urdf')}])
    return LaunchDescription([
        webots,
        driver,
        Node(package='p09_webots_robot', executable='avoider', output='screen'),
        RegisterEventHandler(OnProcessExit(
            target_action=webots, on_exit=[EmitEvent(event=Shutdown())])),
    ])
