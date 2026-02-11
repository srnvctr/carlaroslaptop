import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    rob_pkg_launch_dir = get_package_share_directory('carla_ros_bridge')
    wp_pkg_launch_dir = get_package_share_directory('carla_waypoint_publisher')
    spawn_pkg_launch_dir = get_package_share_directory('carla_spawn_objects')
    manual_pkg_launch_dir = get_package_share_directory('carla_manual_control')
    master_launch_dir = os.path.join(get_package_share_directory('task_launch'), 'launch')
    
    # Resolve project root for the objects definition file
    home_dir = os.environ["HOME"]
    carla_project_root = os.environ.get(
        "CARLA_PROJECT_ROOT",
        os.path.join(home_dir, "CARLA", "CARLA_PROJECT_MIGRATE")
    )

    # Construct full path to your JSON file
    vehicle_def_file_path = os.path.join(
        carla_project_root,
        "carla_ros2_ws",
        "src",
        "Self-Driving-Car-CARLA-ROS2",
        "car_definition_file.json"
    )

    carla_bridge_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
             os.path.join(rob_pkg_launch_dir, 'carla_ros_bridge.launch.py')
        )
    )

    ego_vehicle_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
             os.path.join(spawn_pkg_launch_dir, 'carla_example_ego_vehicle.launch.py')
        ),
        launch_arguments={
            'objects_definition_file': LaunchConfiguration('objects_definition_file'),
            'role_name': LaunchConfiguration('role_name'),
        }.items()
    )

    manual_control_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
             os.path.join(manual_pkg_launch_dir, 'carla_manual_control.launch.py')
        ),
        launch_arguments={
            'role_name': LaunchConfiguration('role_name'),
        }.items()
    )

    way_point_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
             os.path.join(wp_pkg_launch_dir,'carla_waypoint_publisher.launch.py')
        ),
        launch_arguments={
            'role_name': LaunchConfiguration('role_name'),
        }.items()
    )

    control_navig_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
             os.path.join(master_launch_dir,'multi_node_launch.py')
        ),
        launch_arguments={
            'role_name': LaunchConfiguration('role_name'),
            'enable_spd_cmd': LaunchConfiguration('enable_spd_cmd'),
            'enable_collision_monitor': LaunchConfiguration('enable_collision_monitor'),
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            name='role_name',
            default_value='ego_vehicle'
        ),
        DeclareLaunchArgument(
            name='objects_definition_file',
            default_value=vehicle_def_file_path
        ),
        DeclareLaunchArgument(
            name='enable_spd_cmd',
            default_value='true'
        ),
        DeclareLaunchArgument(
            name='enable_collision_monitor',
            default_value='true'
        ),
        carla_bridge_launch,
        ego_vehicle_launch,
        manual_control_launch,
        way_point_launch,
        control_navig_launch
    ])
