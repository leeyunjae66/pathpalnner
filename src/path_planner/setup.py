from setuptools import find_packages, setup

package_name = 'path_planner'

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
    maintainer='사용자 이름',
    maintainer_email='your_email@example.com',
    description='클릭된 지점을 기반으로 베지어 곡선 경로를 생성하는 패키지입니다.',
    license='TODO: 라이선스 선언',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'path_planner = path_planner.path_planner_node:main',
        ],
    },
)
