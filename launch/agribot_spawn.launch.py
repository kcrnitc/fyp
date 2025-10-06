#!/usr/bin/env python3

from os.path import join
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node

def generate_launch_description():
    # Get bcr_bot package's share directory path
    bcr_bot_path = get_package_share_directory('bcr_bot')
    
    # Retrieve launch configuration arguments
    position_x = LaunchConfiguration("position_x")
    position_y = LaunchConfiguration("position_y")
    orientation_yaw = LaunchConfiguration("orientation_yaw")
    robot_namespace = LaunchConfiguration("robot_namespace", default='bcr_bot')
    
    # Path to the URDF file (not xacro anymore)
    urdf_path = join(bcr_bot_path, 'urdf', 'diff_bot.urdf')

    # Load URDF file into a string
    with open(urdf_path, 'r') as infp:
        robot_description_content = infp.read()

    # Launch the robot_state_publisher node
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_content}]
    )

    # Launch the spawn_entity node to spawn the robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        output='screen',
        arguments=[
            '-topic', '/robot_description',
            '-entity', 'bcr_bot_robot',
            '-z', '0.28',
            '-x', position_x,
            '-y', position_y,
            '-Y', orientation_yaw
        ]
    )

    # Joy node for joystick input
    joy_node = Node(
        package='joy',
        executable='joy_node',
        name='joy_node',
        output='screen'
    )

    # Joy to cmd_vel converter
    joy_to_cmd_vel = Node(
        package='bcr_bot',
        executable='joy_to_cmd_vel.py',
        name='joy_to_cmd_vel',
        output='screen'
    )

    return LaunchDescription([
        # Declare launch arguments
        DeclareLaunchArgument("position_x", default_value="0.0"),
        DeclareLaunchArgument("position_y", default_value="0.0"),
        DeclareLaunchArgument("orientation_yaw", default_value="0.0"),
        DeclareLaunchArgument("robot_namespace", default_value="bcr_bot"),

        robot_state_publisher,
        spawn_entity,
        joy_node,
        joy_to_cmd_vel
    ])
