import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from interfaces.srv import GraspAttitude
from .grasp_estimator import GraspEstimator


class GraspServer(Node):

    def __init__(self):
        super().__init__('grasp_server')

        # Create a subscriber
        self.subscription = self.create_subscription(
            Image, # Topic type
            '/camera/camera/depth/image_rect_raw', # Topic name to subscribe
            self.depth_image_callback, # Callback function to call
            10 # Queue size
        )

        # Create a service server
        self.srv = self.create_service(
            GraspAttitude, # Service type
            'grasp_attitude', # Service name
            self.grasp_service_callback # Callback function
        )

        # Create a GraspEstimator instance
        self.ge = GraspEstimator()

        self.latest_depth_image = None
        self.get_logger().info('Grasp Server has been started.')

    def depth_image_callback(self, msg):
        """Callback function to call when a message is received"""
        self.latest_depth_image = msg

    def grasp_service_callback(self, request, response):
        """Callback function to call when a service is requested"""
        if self.latest_depth_image is None:
            self.get_logger().warn('No depth image received yet')
            response.success = False
            return response

        response.grasp_attitude, response.success = self.ge.estimate(self.latest_depth_image)
        self.get_logger().info('Grasp Service has been requested')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = GraspServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()