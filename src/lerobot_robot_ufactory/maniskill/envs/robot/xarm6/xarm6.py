import os
from copy import deepcopy

import numpy as np
import sapien

from mani_skill.agents.base_agent import BaseAgent, Keyframe
from mani_skill.agents.controllers import *
from mani_skill.agents.registration import register_agent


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
            qpos=np.zeros(6),
            pose=sapien.Pose()
        )
    )

    # ============================================================
    # CONTROLLERS
    # ============================================================

    @property
    def _controller_configs(self):

        arm_pd_joint_pos = PDJointPosControllerConfig(
            self.arm_joint_names,
            lower=None,
            upper=None,
            stiffness=self.arm_stiffness,
            damping=self.arm_damping,
            force_limit=self.arm_force_limit,
            normalize_action=False,
        )

        arm_pd_joint_delta_pos = PDJointPosControllerConfig(
            self.arm_joint_names,
            lower=-0.1,
            upper=0.1,
            stiffness=self.arm_stiffness,
            damping=self.arm_damping,
            force_limit=self.arm_force_limit,
            use_delta=True,
            normalize_action=True,
        )

        controller_configs = dict(
            pd_joint_pos=arm_pd_joint_pos,
            pd_joint_delta_pos=arm_pd_joint_delta_pos,
        )

        return deepcopy(controller_configs)