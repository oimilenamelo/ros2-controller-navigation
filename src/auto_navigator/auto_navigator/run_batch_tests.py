#!/usr/bin/env python3
import os
import subprocess
import time
import yaml
import tempfile


def clean_ros():
    """🔥 Mata TODOS os processos do ROS2/Nav2"""
    os.system("pkill -9 -f nav2")
    os.system("pkill -9 -f controller_server")
    os.system("pkill -9 -f planner_server")
    os.system("pkill -9 -f bt_navigator")
    os.system("pkill -9 -f lifecycle_manager")
    os.system("pkill -9 -f gazebo")
    os.system("pkill -9 -f ros2")
    time.sleep(3)


def merge_yaml(base_file, controller_file):
    with open(base_file) as f:
        base = yaml.safe_load(f)

    with open(controller_file) as f:
        ctrl = yaml.safe_load(f)

    # Atualiza controller_server
    base['controller_server']['ros__parameters'].update(
        ctrl.get('controller_server', {}).get('ros__parameters', {})
    )

    # Atualiza planner_server se existir
    if 'planner_server' in ctrl:
        base['planner_server']['ros__parameters'].update(
            ctrl['planner_server']['ros__parameters']
        )

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".yaml")
    with open(tmp.name, 'w') as f:
        yaml.dump(base, f)

    return tmp.name


def run_test(map_file, controller_file, maps_dir, params_dir):
    base_file = os.path.join(params_dir, "nav2_base.yaml")
    controller_path = os.path.join(params_dir, "controllers", controller_file)

    merged_yaml = merge_yaml(base_file, controller_path)

    launch_cmd = [
        'ros2', 'launch', 'auto_navigator', 'test_navigation.launch.py',
        f'map:={os.path.join(maps_dir, map_file)}',
        f'params_file:={merged_yaml}'
    ]

    print(f"\n🚀 Rodando: {controller_file}")

    # 🔥 Garante ambiente limpo antes de iniciar
    clean_ros()

    process = subprocess.Popen(launch_cmd)

    # Tempo para subir Nav2
    time.sleep(30)

    print("\n📌 Nodes ativos:")
    os.system('ros2 node list')

    time.sleep(5)

    print("\n📌 Dump planner_server:")
    os.system('ros2 param dump /planner_server')

    # 🔥 Finaliza processo principal
    process.kill()
    process.wait()

    # 🔥 Limpa tudo depois
    clean_ros()


def main():
    workspace = os.path.expanduser('~/navigation')

    maps_dir = os.path.join(workspace, 'src/auto_navigator/maps')
    params_dir = os.path.join(workspace, 'src/auto_navigator/params')

    map_file = 'simple_map.yaml'

    controllers = [
        'controllerTEB.yaml',
        'controllerDWB.yaml'
    ]

    # 🔥 Limpeza inicial antes de tudo
    clean_ros()

    for c in controllers:
        run_test(map_file, c, maps_dir, params_dir)


if __name__ == "__main__":
    main()
