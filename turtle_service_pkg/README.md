# turtle_service_pkg

Turtlesim Service 실습용 ROS 2 Python 패키지입니다. `/clear`, `/spawn`, `/turtle1/set_pen` 서비스를 호출합니다.

## 빌드

```bash
mkdir -p ~/ros2_ws/src
cp -r turtle_service_pkg ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --packages-select turtle_service_pkg
source install/setup.bash
```

## 실행

Terminal 1:

```bash
ros2 run turtlesim turtlesim_node
```

Terminal 2:

```bash
ros2 run turtle_service_pkg turtle_services --demo
```

개별 서비스 호출 예시:

```bash
# 화면 지우기
ros2 run turtle_service_pkg turtle_services --clear

# 펜 색상 변경: R G B WIDTH OFF
ros2 run turtle_service_pkg turtle_services --pen 255 0 0 5 0

# 거북이 추가 생성: X Y THETA NAME
ros2 run turtle_service_pkg turtle_services --spawn 3.0 3.0 0.0 turtle2
```

확인 명령:

```bash
ros2 service list
ros2 service type /spawn
ros2 interface show turtlesim/srv/Spawn
```

참고: `/clear` 서비스 타입은 `std_srvs/srv/Empty`입니다.
