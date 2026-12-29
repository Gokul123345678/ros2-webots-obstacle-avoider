import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Range


class Avoider(Node):
    def __init__(self):
        super().__init__('avoider')
        self.declare_parameter('speed', 0.25)
        self.declare_parameter('safe_distance', 0.6)
        self.left = self.right = float('inf')
        self.turn_dir = 0.0
        self.cmd = self.create_publisher(Twist, 'cmd_vel', 1)
        self.create_subscription(Range, 'left_sensor', self.on_left, 1)
        self.create_subscription(Range, 'right_sensor', self.on_right, 1)
        self.create_timer(0.05, self.control)

    def on_left(self, msg):
        self.left = msg.range

    def on_right(self, msg):
        self.right = msg.range

    def control(self):
        safe = self.get_parameter('safe_distance').value
        danger_l = max(0.0, 1.0 - self.left / safe)
        danger_r = max(0.0, 1.0 - self.right / safe)
        cmd = Twist()
        if max(danger_l, danger_r) > 0.6:
            if self.turn_dir == 0.0:
                self.turn_dir = -1.0 if danger_l > danger_r else 1.0
            cmd.angular.z = 1.5 * self.turn_dir
        else:
            self.turn_dir = 0.0
            cmd.linear.x = self.get_parameter('speed').value * (1.0 - max(danger_l, danger_r))
            cmd.angular.z = 2.0 * (danger_r - danger_l)
        self.cmd.publish(cmd)


def main():
    rclpy.init()
    node = None
    try:
        node = Avoider()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
