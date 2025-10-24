import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import torch, time
from mobile_sam import sam_model_registry, SamPredictor
import cv2

class MobileSAMNode(Node):
    def __init__(self):
        super().__init__('mobilesam_node')
        self.bridge = CvBridge()

        self.get_logger().info("Loading MobileSAM model...")
        sam_checkpoint = "/root/spot_ws/src/perception/mobilesam_ros/checkpoints/mobile_sam.pt"
        model_type = "vit_t"
        self.model = sam_model_registry[model_type](checkpoint=sam_checkpoint).to("cuda")
        self.model.eval()
        self.predictor = SamPredictor(self.model)

        self.create_subscription(Image, "/camera/color/image_raw", self.image_callback, 10)
        self.get_logger().info("MobileSAM node ready.")

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        start = time.time()

        # Example: create dummy mask prediction
        input_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.predictor.set_image(input_image)
        masks, _, _ = self.predictor.predict(
            point_coords=None,
            point_labels=None,
            multimask_output=False
        )

        elapsed = (time.time() - start) * 1000
        self.get_logger().info(f"Processed frame in {elapsed:.1f} ms")

def main():
    rclpy.init()
    node = MobileSAMNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
