import numpy as np
import cv2
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

WIDTH, HEIGHT = 640, 480


class ClickSteering(Node):
    def __init__(self):
        super().__init__("click_steering")
        self.declare_parameter("speed", 0.2)
        self.speed = self.get_parameter("speed").value

        self.publisher = self.create_publisher(Twist, "/cmd_vel", 10)
        self.command = "stop"
        self.click = None

        cv2.namedWindow("Click steering")
        cv2.setMouseCallback("Click steering", self.on_mouse)
        self.timer = self.create_timer(0.1, self.update)   # 10 Hz

    def on_mouse(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            self.click = (x, y)
            self.command = "forward" if y < HEIGHT / 2 else "backward"
        elif event == cv2.EVENT_RBUTTONDOWN:
            self.click = None
            self.command = "stop"

    def update(self):
        twist = Twist()
        if self.command == "forward":
            twist.linear.x = self.speed
        elif self.command == "backward":
            twist.linear.x = -self.speed
        self.publisher.publish(twist)

        img = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        cv2.line(img, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), (255, 255, 255), 1)
        cv2.putText(img, "FORWARD", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.putText(img, "BACKWARD", (10, HEIGHT - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        if self.click:
            cv2.circle(img, self.click, 6, (0, 255, 255), -1)
        cv2.putText(img, self.command, (WIDTH - 160, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        cv2.imshow("Click steering", img)
        cv2.waitKey(1)


def main():
    rclpy.init()
    node = ClickSteering()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.publisher.publish(Twist())   # stop the robot on exit
        cv2.destroyAllWindows()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
