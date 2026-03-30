#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class TurtleShapeNode(Node):
    def __init__(self):
        super().__init__('turtle_shape_node')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.v = 1.0
        self.r = 1.0

        self.omega = self.v / self.r
        self.straight_time = 2 * self.r / self.v
        self.arc_time = math.pi * self.r / self.v
        self.turn_time = (math.pi / 2) / self.omega  

        self.state = 'INIT_TURN'
        self.elapsed = 0.0
        self.dt = 0.1

        self.timer = self.create_timer(self.dt, self.timer_callback)

    def timer_callback(self):
        msg = Twist()
        if self.state == 'INIT_TURN':
            if self.elapsed < self.turn_time:
                msg.linear.x = 0.0
                msg.angular.z = self.omega
                self.elapsed += self.dt
            else:
                self.state = 'STRAIGHT'
                self.elapsed = 0.0
        elif self.state == 'STRAIGHT':
            if self.elapsed < self.straight_time:
                msg.linear.x = self.v
                msg.angular.z = 0.0
                self.elapsed += self.dt
            else:
                self.state = 'STOP1'
                self.elapsed = 0.0
        elif self.state == 'STOP1':
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            if self.elapsed < 0.5:
                self.elapsed += self.dt
            else:
                self.state = 'INIT_TURN2'   
                self.elapsed = 0.0
        elif self.state == 'INIT_TURN2':
            if self.elapsed < self.turn_time:
                msg.linear.x = 0.0
                msg.angular.z = -self.omega  
                self.elapsed += self.dt
            else:
                self.state = 'SEMICIRCLE'
                self.elapsed = 0.0
        elif self.state == 'SEMICIRCLE':
            if self.elapsed < self.arc_time:
                msg.linear.x = self.v
                msg.angular.z = -self.omega
                self.elapsed += self.dt
            else:
                self.state = 'STOP2'
                self.elapsed = 0.0
        elif self.state == 'STOP2':
            msg.linear.x = 0.0
            msg.angular.z = 0.0

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleShapeNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()