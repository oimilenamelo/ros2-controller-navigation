from setuptools import setup
import os
from glob import glob

package_name = 'auto_navigator'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
       
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),

        (os.path.join('share', package_name, 'params'),
            glob('params/*.yaml')),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='milena',
    maintainer_email='milena@email.com',
    description='Auto navigation testing',
    license='TODO',
    entry_points={
        'console_scripts': [
            'run_batch_tests = auto_navigator.run_batch_tests:main',
        ],
    },
)
