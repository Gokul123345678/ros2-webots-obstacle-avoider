from glob import glob

from setuptools import setup

package_name = 'p09_webots_robot'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/urdf', glob('urdf/*')),
        ('share/' + package_name + '/worlds', glob('worlds/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Gokul Parthasarathy',
    maintainer_email='Gokul123345678@users.noreply.github.com',
    description='Obstacle Avoider in Webots',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'avoider = p09_webots_robot.avoider:main',
        ],
    },
)
