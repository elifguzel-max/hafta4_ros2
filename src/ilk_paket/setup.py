from setuptools import setup

package_name = 'ilk_paket'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='elif',
    maintainer_email='elif@todo.todo',
    description='Ilk ROS 2 publisher ve subscriber paketi',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'yayinci = ilk_paket.publisher_node:main',
            'dinleyici = ilk_paket.subscriber_node:main',
        ],
    },
)
