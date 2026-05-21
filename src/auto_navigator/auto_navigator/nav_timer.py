#!/usr/bin/env python3
import time
import subprocess

def timed_navigation(command):
    start = time.time()
    subprocess.run(command, shell=True)
    end = time.time()
    print(f"⏱️  Tempo total: {end - start:.2f} segundos")

if __name__ == "__main__":
    cmd = "ros2 launch nav2_bringup bringup_launch.py map:=mapa1.yaml params_file:=controllerDWB.yaml"
    timed_navigation(cmd)
