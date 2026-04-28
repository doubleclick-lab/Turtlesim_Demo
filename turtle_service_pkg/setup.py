from setuptools import find_packages, setup

package_name = 'turtle_service_pkg'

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
    description='Turtlesim service demo package that calls /clear, /spawn, and /turtle1/set_pen.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'turtle_services = turtle_service_pkg.service_tools:main',
        ],
    },
)
