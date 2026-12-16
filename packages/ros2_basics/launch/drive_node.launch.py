import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import EnvironmentVariable, LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    # the robot name is a launch argument; it defaults to the VEHICLE_NAME environment variable
    veh = LaunchConfiguration("veh")
    car_cmd_topic = LaunchConfiguration("car_cmd_topic")
    # default parameters of the node, installed by setup.py under share/ros2_basics/config/
    config = os.path.join(get_package_share_directory("ros2_basics"), "config", "drive_node", "default.yaml")
    return LaunchDescription([
        DeclareLaunchArgument("veh", default_value=EnvironmentVariable("VEHICLE_NAME"),
                              description="robot name (namespace of every topic)"),
        # The kinematics_node of the robot's stack reads car commands on `car_cmd`. Remap the output elsewhere
        # (e.g. `car_cmd_topic:=drive_node/dry_run`) to run the node without moving the robot (notebook 11).
        DeclareLaunchArgument("car_cmd_topic",
                              default_value=EnvironmentVariable("CAR_CMD_TOPIC", default_value="car_cmd"),
                              description="topic (relative to the robot namespace) the node publishes car commands on"),
        Node(
            package="ros2_basics",
            executable="drive_node",
            name="drive_node",
            namespace=veh,
            parameters=[config],
            # remapping: the name used in the code -> the name used on this robot
            remappings=[("car_cmd", car_cmd_topic)],
            output="screen",
            emulate_tty=True,
        ),
    ])
