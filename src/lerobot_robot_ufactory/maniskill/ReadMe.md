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
### envs
--> contains robot urdfs and the task or env files with environemnt setup and task parameters
| Environment File | Description |
| --------------- | --------------- |
| xarm_singulate.py  | pick and place task with urdf from internet, no collision meshes |
| xarm_singulate_v2.py   | pick and place task with xarm6 from maniskill library |
### deploy_utils
--> contains .stl files for objects in sim environment