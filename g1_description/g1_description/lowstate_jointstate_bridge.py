#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from unitree_hg.msg import LowState

ACTIVE_MOTOR_IDS = [
    0,1,2,3,4,5,
    6,7,8,9,10,11,12,
    16,17,18,19,20,
    24,25,26,27,28
]

class G1JointStateBridge(Node):
    def __init__(self):
        super().__init__('g1_joint_state_bridge')

        self.pub = self.create_publisher(JointState, '/joint_states', 10)
        self.sub = self.create_subscription(LowState, 'lf/lowstate', self.callback, 10)

        # Must match EXACT motor ID order from hardware
        self.joint_names = [
            "left_hip_pitch_joint",
            "left_hip_roll_joint",
            "left_hip_yaw_joint",
            "left_knee_joint",
            "left_ankle_pitch_joint",
            "left_ankle_roll_joint",
            "right_hip_pitch_joint",
            "right_hip_roll_joint",
            "right_hip_yaw_joint",
            "right_knee_joint",
            "right_ankle_pitch_joint",
            "right_ankle_roll_joint",
            "waist_yaw_joint",
            "left_shoulder_pitch_joint",
            "left_shoulder_roll_joint",
            "left_shoulder_yaw_joint",
            "left_elbow_joint",
            "left_wrist_roll_joint",
            "right_shoulder_pitch_joint",
            "right_shoulder_roll_joint",
            "right_shoulder_yaw_joint",
            "right_elbow_joint",
            "right_wrist_roll_joint"
        ]

    def callback(self, msg: LowState):
        # count zeros / inactive for debug
        zeros = sum(1 for m in msg.motor_state if float(m.q) == 0.0)
        inactive = sum(1 for m in msg.motor_state if m.mode == 0)
        self.get_logger().debug(f'zeros={zeros} inactive={inactive}')

        # choose positions explicitly from the motor IDs you want
        positions = [msg.motor_state[i].q for i in ACTIVE_MOTOR_IDS]

        if len(positions) != len(self.joint_names):
            self.get_logger().error(
                f'length mismatch: positions={len(positions)} names={len(self.joint_names)}'
            )
            return

        js = JointState()
        js.header.stamp = self.get_clock().now().to_msg()
        js.name = self.joint_names
        js.position = positions
        self.pub.publish(js)

def main(args=None):
    rclpy.init(args=args)
    node = G1JointStateBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
