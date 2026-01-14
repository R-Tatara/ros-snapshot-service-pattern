from setuptools import find_packages, setup

package_name = 'grasp_pose_estimator'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='roy',
    maintainer_email='rabumel.dpl@gmail.com',
    description='Grasp pose estimation package for RealSense',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'grasp_server = grasp_pose_estimator.grasp_server:main'
        ],
    },
)
