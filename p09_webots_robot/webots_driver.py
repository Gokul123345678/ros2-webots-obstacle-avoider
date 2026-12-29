from geometry_msgs.msg import Twist
import rclpy

WHEEL_RADIUS = 0.05
HALF_SEPARATION = 0.12


class WebotsDriver:
    def init(self, webots_node, properties):
        robot = webots_node.robot
        self.left = robot.getDevice('left wheel motor')
        self.right = robot.getDevice('right wheel motor')
        for motor in (self.left, self.right):
            motor.setPosition(float('inf'))
            motor.setVelocity(0.0)
        self.target = Twist()
        if not rclpy.ok():
            rclpy.init(args=None)
        self.node = rclpy.create_node('webots_bot_driver')
        self.node.create_subscription(Twist, 'cmd_vel', self.on_cmd, 1)

    def on_cmd(self, msg):
        self.target = msg

    def step(self):
        rclpy.spin_once(self.node, timeout_sec=0)
        v, w = self.target.linear.x, self.target.angular.z
        self.left.setVelocity((v - w * HALF_SEPARATION) / WHEEL_RADIUS)
        self.right.setVelocity((v + w * HALF_SEPARATION) / WHEEL_RADIUS)
