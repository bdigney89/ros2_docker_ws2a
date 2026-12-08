import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # Declare launch arguments
    robo_claw_config_file_arg = DeclareLaunchArgument(
        'robo_claw_config_file',
        default_value=PathJoinSubstitution([
            FindPackageShare('roboclaw_driver'),
            'config',
            'motor_driver.yaml'
        ]),
        description='Path to the configuration file'
    )
    bno08x_config_file_arg = DeclareLaunchArgument(
        'bno08x_config_file',
        default_value=PathJoinSubstitution([
            FindPackageShare('bno08x_driver'),
            'config',
            'bno085_i2c.yaml'
        ]),
        description='Path to the BNO085 configuration file'
    )

    bno08x_driver_node = Node(
        package='bno08x_driver',
        executable='bno08x_driver',
        name='bno08x_driver',
        parameters=[
            LaunchConfiguration('bno08x_config_file')
        ],          
        output='screen',
        emulate_tty=True
    )

    # RoboClaw driver node
    roboclaw_driver_node = Node(
        package='roboclaw_driver',
        executable='roboclaw_driver_node',
        name='roboclaw_driver',
        parameters=[
            LaunchConfiguration('robo_claw_config_file')
        ],
        #remappings=[('/odom', '/sigyn/wheel_odom')
        #],
        output='screen',
        emulate_tty=True
    )

    return LaunchDescription([
        robo_claw_config_file_arg,
        bno08x_config_file_arg,
        bno08x_driver_node,
        roboclaw_driver_node
    ])
