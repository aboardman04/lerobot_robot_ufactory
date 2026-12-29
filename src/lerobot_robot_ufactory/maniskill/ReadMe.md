# Setup

# Commands
### Simulate an Environment
```bash
python test_sim_env.py
```
### Teleoperate in Sim
### Train Environment Task
```bash
python train_sim.py --num_envs=128 --num-updates 4
```
### Record Sucessful Sim Episodes

# File Setup
| File | Description |
| --------------- | --------------- |
| teleop.py  | Teleoperate the robot in sim in chosen environment, control individual joints with keyboard commands to test robot positions and sim physics.|
| test_robot.py  | Loads robot to confirm geometry. |
| train_sim.py  | Trains RL in sim based on rewards and penalties described in the chosen environment. |
| env_cal.py  | (needs work to be compatable with xarm6 geom) allows calibration of camera position and colors in environment for more accuraet sim-to-real conversion. |

### envs
--> contains robot urdfs and the task or env files with environemnt setup and task parameters
| Environment File | Description |
| --------------- | --------------- |
| xarm_singulate.py  | pick and place task with urdf from internet, no collision meshes |
| xarm_singulate_v2.py   | pick and place task with xarm6 from maniskill library |
### deploy_utils
--> contains .stl files for objects in sim environment