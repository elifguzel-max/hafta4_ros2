from setuptools import setup

package_name = 'otonom_karar'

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
    description='Otonom arac sensor ve karar node paketi',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'sensor = otonom_karar.sensor_node:main',
            'karar = otonom_karar.karar_node:main',
        ],
    },
)
