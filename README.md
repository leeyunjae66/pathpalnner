mapserver 실행</br>
.yaml파일이 있는 폴더에 들어 간 후, </br>
$ ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=your_map.yaml</br>
$ ros2 lifecycle set /map_server configure</br>
$ ros2 lifecycle set /map_server activate</br>

rviz 실행</br>
Map Topic의 QoS 설정</br>
Publisher(map_server): Durability: TRANSIENT_LOCAL</br>
Subscriber(rviz): Durability: VOLATILE</br>
위와같이 rviz에서 토픽 설정을 맞춘다</br>

path_plnner 실행</br>
$ ros2 run path_planner path_planner
