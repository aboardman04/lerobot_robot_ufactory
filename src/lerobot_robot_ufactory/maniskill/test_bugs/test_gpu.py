import gymnasium as gym
import numpy as np
import envs
import mani_skill.envs

env_id = 'XLiftInstruments-v1'
env = gym.make(
    env_id,
    num_envs=16,
    obs_mode="rgb",
    control_mode="pd_joint_delta_pos",
    sim_backend="gpu",
    render_backend="gpu"
)
obs, info = env.reset()
for step in range(5):
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)
    print("Reward:", reward)
env.close()
