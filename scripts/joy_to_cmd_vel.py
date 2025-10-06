#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist

class JoyToCmdVel(Node):
    def __init__(self):
        super().__init__('joy_to_cmd_vel')
        
        # Simple scaling factors
        self.linear_scale = 1.0
        self.angular_scale = 1.0
        
        # Publishers and subscribers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.joy_sub = self.create_subscription(Joy, '/joy', self.joy_callback, 10)
        
        self.get_logger().info('Joy to cmd_vel converter started - Left stick: forward/back, Right stick: turn left/right')
        
    def joy_callback(self, msg):
        # Create twist message
        twist = Twist()
        
        # Map joystick axes to robot motion
        # Left stick vertical (axis 1) -> linear.x (forward/backward)
        # Right stick horizontal (axis 3) -> angular.z (turn left/right)
        if len(msg.axes) > 1:
            twist.linear.x = msg.axes[1] * self.linear_scale
        if len(msg.axes) > 3:
            twist.angular.z = msg.axes[3] * self.angular_scale
            
        # Publish the command
        self.cmd_vel_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = JoyToCmdVel()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
