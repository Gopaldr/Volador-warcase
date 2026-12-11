#!/usr/bin/env python3
"""Convert the detector's bgr8 debug image to rgb8 so Gazebo's Image Display can show it.

/detector/debug_image (bgr8)  ->  /detector/debug_image_rgb (rgb8)

Run with the SYSTEM python, not a venv/conda env:
    /usr/bin/python3 -s task_tank_inference/bgr_to_rgb_bridge.py
"""
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class BgrToRgb(Node):
    def __init__(self):
        super().__init__("bgr_to_rgb_bridge")
        self.pub = self.create_publisher(Image, "/detector/debug_image_rgb", 10)
        self.sub = self.create_subscription(Image, "/detector/debug_image", self.cb, 10)
        self.get_logger().info("Converting /detector/debug_image (bgr8) -> /detector/debug_image_rgb (rgb8)")

    def cb(self, msg: Image):
        if msg.encoding not in ("bgr8", "rgb8"):
            self.get_logger().warn(f"Unsupported encoding {msg.encoding}", throttle_duration_sec=5.0)
            return
        out = Image()
        out.header = msg.header
        out.height, out.width = msg.height, msg.width
        out.encoding = "rgb8"
        out.is_bigendian = msg.is_bigendian
        out.step = msg.width * 3
        row = msg.step
        arr = np.frombuffer(msg.data, dtype=np.uint8).reshape(msg.height, row)[:, : msg.width * 3]
        arr = arr.reshape(msg.height, msg.width, 3)
        if msg.encoding == "bgr8":
            arr = arr[:, :, ::-1]
        out.data = np.ascontiguousarray(arr).tobytes()
        self.pub.publish(out)


def main():
    rclpy.init()
    node = BgrToRgb()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
