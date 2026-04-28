from setuptools import find_packages, setup

package_name = 'turtle_topic_pkg'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml', 'README.md']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Double Click',
    maintainer_email='doubleclick@example.com',
    description='Turtlesim topic demo package that publishes Twist messages to /turtle1/cmd_vel.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'topic_circle = turtle_topic_pkg.topic_circle:main',
        ],
    },
)
