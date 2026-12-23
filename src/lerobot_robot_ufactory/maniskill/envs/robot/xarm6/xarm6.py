import os
from copy import deepcopy

import numpy as np
import sapien
import torch

from mani_skill.agents.base_agent import BaseAgent, Keyframe
from mani_skill.agents.controllers import *
from mani_skill.agents.registration import register_agent
from mani_skill.utils import common


@register_agent()
class XArm6(BaseAgent):

    uid = "xarm6"

    # ============================================================
    # ROBOT DESCRIPTION
    # ============================================================

    urdf_path = os.path.join(
        os.path.dirname(__file__),
        "xarm6.urdf"
    )

    # ============================================================
    # JOINT CONFIGURATION
    # ============================================================

    arm_joint_names = [
        "joint1",
        "joint2",
        "joint3",
        "joint4",
        "joint5",
        "joint6",
    ]

    gripper_joint_names = [
        "drive_joint",
        "left_inner_knuckle_joint",
        "right_outer_knuckle_joint",
        "right_inner_knuckle_joint",
        "left_finger_joint",
        "right_finger_joint"
    ]

    # ============================================================
    # CONTROLLER PARAMETERS
    # ============================================================

    arm_stiffness = 1000
    arm_damping = 100
    arm_force_limit = 100

    # ============================================================
    # INITIAL CONFIGURATION
    # ============================================================

    keyframes = dict(
        home=Keyframe(
            qpos=np.zeros(12),
            pose=sapien.Pose()
        )
    )

    # ============================================================
    # CONTROLLERS
    # ============================================================

    @property
    def tcp(self):
        return self.robot.links_map["link_tcp"]

    @property
    def tcp_pose(self):
        return self.tcp.pose

    @property
    def tcp_pos(self):
        return self.tcp.pose.p

    def _after_loading_articulation(self):
        super()._after_loading_articulation()
        self.finger1_link = self.robot.links_map["left_finger"]
        self.finger2_link = self.robot.links_map["right_finger"]
        self.finger1_tip = self.finger1_link
        self.finger2_tip = self.finger2_link

    def is_touching(self, object: sapien.Entity):
        """Check if the robot is touching an object"""
        l_contact_forces = self.scene.get_pairwise_contact_forces(
            self.finger1_link, object
        )
        r_contact_forces = self.scene.get_pairwise_contact_forces(
            self.finger2_link, object
        )
        lforce = torch.linalg.norm(l_contact_forces, axis=1)
        rforce = torch.linalg.norm(r_contact_forces, axis=1)
        return torch.logical_or(lforce >= 1e-2, rforce >= 1e-2)

    def is_grasping(self, object: sapien.Entity, min_force=0.5, max_angle=110):
        """Check if the robot is grasping an object"""
        l_contact_forces = self.scene.get_pairwise_contact_forces(
            self.finger1_link, object
        )
        r_contact_forces = self.scene.get_pairwise_contact_forces(
            self.finger2_link, object
        )
        lforce = torch.linalg.norm(l_contact_forces, axis=1)
        rforce = torch.linalg.norm(r_contact_forces, axis=1)

        # direction to open the gripper
        ldirection = self.finger1_link.pose.to_transformation_matrix()[..., :3, 1]
        rdirection = -self.finger2_link.pose.to_transformation_matrix()[..., :3, 1]
        langle = common.compute_angle_between(ldirection, l_contact_forces)
        rangle = common.compute_angle_between(rdirection, r_contact_forces)
        lflag = torch.logical_and(
            lforce >= min_force, torch.rad2deg(langle) <= max_angle
        )
        rflag = torch.logical_and(
            rforce >= min_force, torch.rad2deg(rangle) <= max_angle
        )
        return torch.logical_and(lflag, rflag)

    @property
    def _controller_configs(self):
        active_joint_names = [j.name for j in self.robot.active_joints]
        
        arm_pd_joint_pos = PDJointPosControllerConfig(
            active_joint_names,
            lower=None,
            upper=None,
            stiffness=self.arm_stiffness,
            damping=self.arm_damping,
            force_limit=self.arm_force_limit,
            normalize_action=False,
        )

        arm_pd_joint_delta_pos = PDJointPosControllerConfig(
            active_joint_names,
            lower=-0.1,
            upper=0.1,
            stiffness=self.arm_stiffness,
            damping=self.arm_damping,
            force_limit=self.arm_force_limit,
            use_delta=True,
            normalize_action=True,
        )

        arm_pd_joint_target_delta_pos = PDJointPosControllerConfig(
            active_joint_names,
            lower=-0.1,
            upper=0.1,
            stiffness=self.arm_stiffness,
            damping=self.arm_damping,
            force_limit=self.arm_force_limit,
            use_delta=True,
            use_target=True,
            normalize_action=True,
        )

        controller_configs = dict(
            pd_joint_pos=arm_pd_joint_pos,
            pd_joint_delta_pos=arm_pd_joint_delta_pos,
            pd_joint_target_delta_pos=arm_pd_joint_target_delta_pos,
        )

        return deepcopy(controller_configs)