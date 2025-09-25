import rclpy as rp
from rclpy.node import Node
from nav_msgs.msg import Path
from geometry_msgs.msg import PoseStamped, PointStamped

# numpy 라이브러리가 필요합니다. 설치: pip install numpy
import numpy as np

class PathGenerator(Node):
    """
    클릭된 지점을 기반으로 3차 베지어 곡선을 생성하고,
    이를 /path 토픽으로 발행하는 ROS 2 노드.
    """
    def __init__(self):
        super().__init__('path_generator')
        
        # /path 토픽 발행자
        self.publisher_ = self.create_publisher(Path, '/path', 10)
        
        # /clicked_point 토픽 구독자
        self.subscription = self.create_subscription(
            PointStamped, '/clicked_point', self.clicked_point_callback, 10)
            
        self.cp_list = []  # 클릭 순서대로 제어점(CP)을 저장할 리스트

    def clicked_point_callback(self, msg: PointStamped):
        """
        /clicked_point 토픽에서 새로운 지점이 수신될 때 호출되는 콜백 함수.
        """
        # 수신된 지점을 제어점(CP) 리스트에 추가
        self.cp_list.append(np.array([msg.point.x, msg.point.y, msg.point.z]))
        
        self.get_logger().info(
            f"[{len(self.cp_list)}] 지점 추가: x={msg.point.x:.2f}, y={msg.point.y:.2f}"
        )

        # 제어점이 4개 모이면 베지어 곡선을 생성하여 발행
        if len(self.cp_list) % 4 == 0:
            last4_cps = self.cp_list[-4:]
            self.get_logger().info("4개 지점 수신 완료. 베지어 곡선을 생성합니다.")
            self.generate_and_publish_bezier_path(last4_cps)
            
    def generate_and_publish_bezier_path(self, control_points):
        """
        주어진 4개의 제어점을 사용하여 3차 베지어 곡선을 생성하고 발행.
        """
        path_msg = Path()
        path_msg.header.stamp = self.get_clock().now().to_msg()
        path_msg.header.frame_id = "map"
        
        poses = []
        num_points = 50  # 경로를 구성할 점의 개수 (정밀도)
        
        for i in range(num_points):
            t = float(i) / float(num_points - 1)
            
            # 3차 베지어 곡선 공식: B(t) = (1-t)³P₀ + 3(1-t)²tP₁ + 3(1-t)t²P₂ + t³P₃
            # P₀, P₁, P₂, P₃는 제어점
            point = (1 - t)**3 * control_points[0] + \
                    3 * (1 - t)**2 * t * control_points[1] + \
                    3 * (1 - t) * t**2 * control_points[2] + \
                    t**3 * control_points[3]
            
            pose = PoseStamped()
            pose.header.stamp = path_msg.header.stamp
            pose.header.frame_id = "map"
            
            # 계산된 점을 PoseStamped 메시지에 할당
            pose.pose.position.x = point[0]
            pose.pose.position.y = point[1]
            pose.pose.position.z = point[2]
            
            # 오리엔테이션은 일단 기본값(정면)으로 설정
            pose.pose.orientation.w = 1.0
            
            poses.append(pose)
        
        path_msg.poses = poses
        self.publisher_.publish(path_msg)
        self.get_logger().info(f"베지어 곡선 경로를 발행했습니다. (점 개수: {len(poses)}개)")

def main(args=None):
    rp.init(args=args)
    node = PathGenerator()
    rp.spin(node)
    node.destroy_node()
    rp.shutdown()

if __name__ == '__main__':
    main()