import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int8


class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.publisher = self.create_publisher(String, 'chatter', 10)
        self.additional_publisher = self.create_publisher(Int8, 'numeric_chatter', 10)

        timer_in_seconds = 0.5
        self.timer = self.create_timer(timer_in_seconds, self.talker_callback)
        self.counter = 0

    def talker_callback(self):
        msg = String()
        msg.data = f'Hello World, {self.counter}'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')
        
        new_msg = Int8()
        new_msg.data = self.counter
        self.additional_publisher.publish(new_msg)
        self.get_logger().info(f'Publishing: {new_msg.data}')
                
        self.counter += 1
        
        if self.counter > 127:
            self.counter = 0


def main(args = None):
    rclpy.init(args = args)

    talker = Talker()
    rclpy.spin(talker)


if __name__ == '__main__':
    main()


