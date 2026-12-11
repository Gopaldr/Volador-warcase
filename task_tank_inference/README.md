# Tank detection in Gazebo (ROS 2 Humble + Gazebo Garden)

Pipeline: Gazebo camera -> ros_gz_bridge -> /camera -> C++ ONNX detector ->
/detector/debug_image -> bgr_to_rgb_bridge.py -> /detector/debug_image_rgb ->
ros_gz_bridge -> Gazebo Image Display.

## Files
- gazebo/tank_detection_world.sdf - world with the M1A1 Abrams model and a 640x480 camera on /camera
- gazebo/tank_detection_gui.config - Gazebo GUI with an Image Display panel for the detections
- bgr_to_rgb_bridge.py - converts the detector's bgr8 debug image to rgb8 for Gazebo

## Run
1. Build: `colcon build --packages-up-to detector`
2. Set `model_path` in src/detector/config/detector.yaml to your ONNX model
3. Terminal 1: `gz sim -r --gui-config task_tank_inference/gazebo/tank_detection_gui.config task_tank_inference/gazebo/tank_detection_world.sdf`
4. Terminal 2: `ros2 run ros_gz_bridge parameter_bridge '/camera@sensor_msgs/msg/Image[gz.msgs.Image' '/detector/debug_image_rgb@sensor_msgs/msg/Image]gz.msgs.Image'`
5. Terminal 3: `ros2 launch detector detector.launch.py`
6. Terminal 4: `/usr/bin/python3 -s task_tank_inference/bgr_to_rgb_bridge.py`

## Result
The Gazebo Image Display shows a green box around the tank.
