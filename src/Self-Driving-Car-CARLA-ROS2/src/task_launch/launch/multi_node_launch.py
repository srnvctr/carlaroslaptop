from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    role_name = LaunchConfiguration('role_name')
    enable_spd_cmd = LaunchConfiguration('enable_spd_cmd')
    enable_collision_monitor = LaunchConfiguration('enable_collision_monitor')

    return LaunchDescription([
        DeclareLaunchArgument(
            name='role_name',
            default_value='ego_vehicle'
        ),
        DeclareLaunchArgument(
            name='enable_spd_cmd',
            default_value='true'
        ),
        DeclareLaunchArgument(
            name='enable_collision_monitor',
            default_value='true'
        ),
        Node(
            package='carla_ad_agent',
            executable='local_planner',
            name='local_planner',
            parameters=[{'role_name': role_name}],
            namespace='SELF_DRIVE_stack',
            output='screen'
        ),
        Node(
            package='navigation',
            executable='navigation_hmi',
            name='navigation_hmi',
            parameters=[
                {'enable_spd_cmd': enable_spd_cmd},
                {'role_name': role_name}
            ],
            namespace='SELF_DRIVE_stack',
            output='screen'
        ),
        Node(
            package='collision_avoidance_system',
            executable='collision_monitor_control',
            name='collision_monitor_control',
            parameters=[{'role_name': role_name}],
            condition=IfCondition(enable_collision_monitor),
            namespace='SELF_DRIVE_stack',
            output='screen'
        ),
        # Add more nodes similarly
    ])
