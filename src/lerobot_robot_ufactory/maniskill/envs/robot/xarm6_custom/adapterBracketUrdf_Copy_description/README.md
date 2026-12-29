# adapterBracketUrdf_Copy — Robot Description

![adapterBracketUrdf_Copy](images/robot.png)

## Overview

| Property | Value |
|----------|-------|
| Total mass | 2.802 kg |
| Links | 8 |
| Joints | 7 (3 movable) |
| Assemblies | 1 |
| Root link | `base_link` |

## Table of Contents

- [Kinematic Tree](#kinematic-tree)
- [Link Properties](#link-properties)
- [Joint Properties](#joint-properties)
- [Assembly Breakdown](#assembly-breakdown)
- [Quick Start (ROS 2)](#quick-start-ros-2)
- [Files](#files)

## Kinematic Tree

```
base_link
  └─ Rigid_1 [fixed]
    adapter_bracket
      └─ Rigid_2 [fixed]
        paraflex_body_simple
          └─ Revolute_3 [continuous]
            Gripper_Gear [BAKE]
          └─ Slider_10 [prismatic]
            adapterBracketUrdf_Copy_paraflex_fin_holder
              └─ Rigid_11 [fixed]
                adapterBracketUrdf_Copy_soft_fin_2
          └─ Slider_12 [prismatic]
            adapterBracketUrdf_Copy_paraflex_fin_holder_2
              └─ Rigid_13 [fixed]
                adapterBracketUrdf_Copy_soft_fin
```

## Link Properties

| Link | Mass (kg) | Material | Collision | Bodies |
|------|-----------|----------|-----------|--------|
| `Gripper_Gear` | 0.0133 | Steel | visual_reuse | 1 |
| `adapterBracketUrdf_Copy_paraflex_fin_holder` | 0.0000 | ABS_Plastic | visual_reuse | 1 |
| `adapterBracketUrdf_Copy_paraflex_fin_holder_2` | 0.0000 | ABS_Plastic | visual_reuse | 1 |
| `adapterBracketUrdf_Copy_soft_fin` | 0.0874 | Steel | visual_reuse | 1 |
| `adapterBracketUrdf_Copy_soft_fin_2` | 0.0874 | Steel | visual_reuse | 1 |
| `adapter_bracket` | 0.0686 | ABS_Plastic | visual_reuse | 1 |
| `base_link` | 1.5602 | Steel | visual_reuse | 3 |
| `paraflex_body_simple` | 0.9854 | Steel | visual_reuse | 1 |

## Joint Properties

| Joint | Type | Parent → Child | Axis | Limits |
|-------|------|---------------|------|--------|
| `Revolute_3` | continuous | `paraflex_body_simple` → `Gripper_Gear` | (0,0,1) | — |
| `Rigid_1` | fixed | `base_link` → `adapter_bracket` | (0,0,1) | — |
| `Rigid_11` | fixed | `adapterBracketUrdf_Copy_paraflex_fin_holder` → `adapterBracketUrdf_Copy_soft_fin_2` | (0,0,1) | — |
| `Rigid_13` | fixed | `adapterBracketUrdf_Copy_paraflex_fin_holder_2` → `adapterBracketUrdf_Copy_soft_fin` | (0,0,1) | — |
| `Rigid_2` | fixed | `adapter_bracket` → `paraflex_body_simple` | (0,0,1) | — |
| `Slider_10` | prismatic | `paraflex_body_simple` → `adapterBracketUrdf_Copy_paraflex_fin_holder` | (0,-1,0) | — |
| `Slider_12` | prismatic | `paraflex_body_simple` → `adapterBracketUrdf_Copy_paraflex_fin_holder_2` | (-0,1,0) | — |

## Assembly Breakdown

### adapterBracketUrdf_Copy

- **Links**: adapter_bracket, base_link, paraflex_body_simple, Gripper_Gear, adapterBracketUrdf_Copy_soft_fin, adapterBracketUrdf_Copy_paraflex_fin_holder, adapterBracketUrdf_Copy_paraflex_fin_holder_2, adapterBracketUrdf_Copy_soft_fin_2
- **Total mass**: 2.802 kg

## Quick Start (ROS 2)

```bash
# 1. Copy package to your ROS 2 workspace
cp -r adapterBracketUrdf_Copy_description ~/ros2_ws/src/

# 2. Build
cd ~/ros2_ws
colcon build --packages-select adapterBracketUrdf_Copy_description
source install/setup.bash

# 3. Visualize in RViz2
ros2 launch adapterBracketUrdf_Copy_description display.launch.py

# 4. Validate URDF structure
check_urdf install/adapterBracketUrdf_Copy_description/share/adapterBracketUrdf_Copy_description/urdf/adapterBracketUrdf_Copy.urdf

# 5. Print kinematic tree
urdf_to_graphviz install/adapterBracketUrdf_Copy_description/share/adapterBracketUrdf_Copy_description/urdf/adapterBracketUrdf_Copy.urdf
```

**Joint control**: The launch file includes `joint_state_publisher_gui` —
use the sliders to move revolute/prismatic joints in RViz2.

**Topic inspection**:
```bash
# See published joint states
ros2 topic echo /joint_states

# See robot description parameter
ros2 param get /robot_state_publisher robot_description
```

## Files

| Path | Description |
|------|-------------|
| `urdf/adapterBracketUrdf_Copy.urdf.xacro` | Top-level xacro (entry point) |
| `urdf/adapterBracketUrdf_Copy.urdf` | Flat URDF (for validation) |
| `urdf/assemblies/` | Per-assembly xacro macros |
| `meshes/` | Visual (OBJ) and collision (STL) meshes |
| `launch/display.launch.py` | Launch robot_state_publisher, RViz, and generated controllers |
| `config/joint_state.yaml` | Joint state publisher config |
| `config/ros2_controllers.yaml` | Generated ros2_control controller manager config |
| `robot_data.yaml` | Supplementary data (beyond URDF) |
| `docs/transforms.md` | Transformation matrices (KaTeX) |

## Customizing

Assemblies tagged `!dummy_` are designed to be swapped out. To replace one:

1. Create your replacement as a xacro macro with the same interface
2. Place it in `urdf/assemblies/`
3. Update the `<xacro:include>` in `urdf/adapterBracketUrdf_Copy.urdf.xacro`
4. Update meshes in `meshes/<your_assembly>/`

The xacro prefix system (`${prefix}`) ensures link names stay unique
when multiple instances of the same assembly are used.

---
*Generated by Fusion URDF/XACRO Exporter v3.1.1*