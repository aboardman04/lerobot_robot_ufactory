import gymnasium as gym
import mani_skill.envs

import envs.robot.xarm6.xarm6

env = gym.make(
    "Empty-v1",
    robot_uids="xarm6",
    obs_mode="none",
    render_mode="human",
)

env.reset()
env.render()