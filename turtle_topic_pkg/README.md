# turtle_topic_pkg

Turtlesim Topic 실습용 ROS 2 Python 패키지입니다. `/turtle1/cmd_vel` 토픽으로 `geometry_msgs/msg/Twist` 메시지를 publish해서 거북이를 원형으로 움직입니다.

## 빌드

```bash
mkdir -p ~/ros2_ws/src
cp -r turtle_topic_pkg ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --packages-select turtle_topic_pkg
source install/setup.bash
```

## 실행

Terminal 1:

```bash
ros2 run turtlesim turtlesim_node
```

Terminal 2:

```bash
ros2 run turtle_topic_pkg topic_circle
```

파라미터 변경 예시:

```bash
ros2 run turtle_topic_pkg topic_circle --ros-args -p linear_x:=1.0 -p angular_z:=2.5 -p hz:=20.0
```

확인 명령:

```bash
ros2 topic list
ros2 topic echo /turtle1/cmd_vel
ros2 topic echo /turtle1/pose
```
