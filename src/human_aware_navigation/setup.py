import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'human_aware_navigation'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
	(os.path.join('share', package_name, 'launch'),
		glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='silala',
    maintainer_email='silala@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
		'turtlebot3_circle = human_aware_navigation.turtlebot3_circle:main',
		'turtlebot3_go2goal = human_aware_navigation.turtlebot3_go2goal:main',
		'turtlebot3_laserscan = human_aware_navigation.turtlebot3_laserscan:main',
		'dynamic_tf_broadcaster = human_aware_navigation.dynamic_tf_broadcaster:main',
		'turtlebot3_mapping = human_aware_navigation.turtlebot3_mapping:main',
		'turtlebot3_recorder = human_aware_navigation.turtlebot3_recorder:main',
        ],
    },
)
