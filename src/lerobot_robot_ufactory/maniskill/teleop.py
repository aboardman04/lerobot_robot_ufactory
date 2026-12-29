import time
import numpy as np
import gymnasium as gym
import pygame

# ============================================================
# IMPORT ENVIRONMENTS
# ============================================================

import envs
import mani_skill.envs


# ============================================================
# CONFIGURATION
# ============================================================

ENV_ID = "XLiftInstruments-v2"

ROBOT_CONTROL_MODE = "pd_joint_vel"

NUM_ENVS = 1

SEED = 1

DOMAIN_RANDOMIZATION = False

SIM_BACKEND = "gpu"


# ============================================================
# SIMULATION FREQUENCY
# ============================================================

# Physics simulation frequency.
# SIM_FREQ = 200

# Robot control frequency.
# Increasing this makes keyboard commands more responsive.
CONTROL_FREQ = 50


# ============================================================
# JOINT VELOCITY SETTINGS
# ============================================================

# Commanded joint velocities.
# Units are rad/s, assuming the velocity controller uses
# physical velocity bounds of -1 to +1.

# You can adjust each joint independently.

JOINT_SPEEDS = [
    0.25,  # Joint 1
    0.25,  # Joint 2
    0.25,  # Joint 3
    0.25,  # Joint 4
    0.25,  # Joint 5
    0.25,  # Joint 6
]


# ============================================================
# GRIPPER SETTINGS
# ============================================================

# Based on your observation, these commands are reversed
# from our original assumptions.

GRIPPER_OPEN = 0.81
GRIPPER_CLOSE = 0.0


# ============================================================
# DISPLAY SETTINGS
# ============================================================

# How frequently terminal positions update.
POSITION_PRINT_INTERVAL = 0.25

# Pygame window dimensions.
WINDOW_WIDTH = 560
WINDOW_HEIGHT = 380


# ============================================================
# KEYBOARD CONTROLS
# ============================================================

# (Positive direction, Negative direction)

JOINT_KEYS = [
    (pygame.K_q, pygame.K_a),  # Joint 1
    (pygame.K_w, pygame.K_s),  # Joint 2
    (pygame.K_e, pygame.K_d),  # Joint 3
    (pygame.K_r, pygame.K_f),  # Joint 4
    (pygame.K_t, pygame.K_g),  # Joint 5
    (pygame.K_y, pygame.K_h),  # Joint 6
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_robot_positions(env):

    robot = env.unwrapped.agent.robot

    qpos = robot.get_qpos()

    # Convert GPU tensor to NumPy.
    if hasattr(qpos, "detach"):
        qpos = qpos.detach().cpu().numpy()

    qpos = np.asarray(qpos)

    # Remove environment batch dimension.
    if qpos.ndim > 1:
        qpos = qpos[0]

    # First six joints are the arm.
    arm_positions = qpos[:6]

    # Seventh joint is the active gripper joint.
    gripper_position = qpos[6]

    return arm_positions, gripper_position


def check_episode_done(terminated, truncated):

    def check(value):

        if hasattr(value, "any"):
            value = value.any()

        if hasattr(value, "item"):
            value = value.item()

        return bool(value)

    return check(terminated) or check(truncated)


# ============================================================
# TERMINAL POSITION DISPLAY
# ============================================================

def print_joint_positions(env):

    arm_positions, gripper_position = get_robot_positions(env)

    positions_deg = np.rad2deg(arm_positions)

    output = []

    for i in range(6):

        output.append(
            f"J{i+1}: {arm_positions[i]:+.3f} rad "
            f"({positions_deg[i]:+.1f} deg)"
        )

    output.append(f"Gripper: {gripper_position:.3f}")

    print(
        "\r" + " | ".join(output) + " " * 10,
        end="",
        flush=True
    )


# ============================================================
# PYGAME DISPLAY
# ============================================================

def update_display(
    screen,
    font,
    env,
    gripper_command,
    episode_done
):

    screen.fill((35, 35, 35))

    arm_positions, gripper_position = get_robot_positions(env)

    positions_deg = np.rad2deg(arm_positions)

    lines = [

        "XARM6 ROBOT TELEOPERATION",

        "",

        "JOINT POSITIONS",

        "Joint 1: "
        f"{arm_positions[0]:+.3f} rad | "
        f"{positions_deg[0]:+.1f} deg",

        "Joint 2: "
        f"{arm_positions[1]:+.3f} rad | "
        f"{positions_deg[1]:+.1f} deg",

        "Joint 3: "
        f"{arm_positions[2]:+.3f} rad | "
        f"{positions_deg[2]:+.1f} deg",

        "Joint 4: "
        f"{arm_positions[3]:+.3f} rad | "
        f"{positions_deg[3]:+.1f} deg",

        "Joint 5: "
        f"{arm_positions[4]:+.3f} rad | "
        f"{positions_deg[4]:+.1f} deg",

        "Joint 6: "
        f"{arm_positions[5]:+.3f} rad | "
        f"{positions_deg[5]:+.1f} deg",

        "",

        f"Gripper position: {gripper_position:.3f}",

        f"Gripper command: "
        f"{'OPEN' if gripper_command == GRIPPER_OPEN else 'CLOSED'}",

        "",

        "JOINT CONTROLS",

        "Q/A | W/S | E/D | R/F | T/G | Y/H",

        f"Joint velocities: {JOINT_SPEEDS}",

        "",

        "C = Open Gripper",

        "O = Close Gripper",

        "ENTER = Reset Environment",

        "ESC = Quit",

    ]

    if episode_done:

        lines.extend([
            "",
            "EPISODE FINISHED",
            "Press ENTER to reset."
        ])

    for i, line in enumerate(lines):

        text_surface = font.render(
            line,
            True,
            (255, 255, 255)
        )

        screen.blit(
            text_surface,
            (15, 10 + i * 19)
        )

    pygame.display.flip()


# ============================================================
# ENVIRONMENT CREATION
# ============================================================

def make_env():

    print(f"\nLoading environment: {ENV_ID}")

    env = gym.make(
        ENV_ID,
        num_envs=NUM_ENVS,
        obs_mode="state",
        render_mode="human",
        sim_backend=SIM_BACKEND,
        control_mode=ROBOT_CONTROL_MODE,
        domain_randomization=DOMAIN_RANDOMIZATION,
        reconfiguration_freq=None,

        # sim_freq=SIM_FREQ,
        # control_freq=CONTROL_FREQ,

    )

    obs, info = env.reset(seed=SEED)

    print("\nEnvironment loaded successfully.")

    print("Robot:", env.unwrapped.agent.robot)

    print("Controller:", env.unwrapped.agent.controller)

    print("Action space:", env.action_space)

    print("Action dimensions:", env.action_space.shape)

    return env


# ============================================================
# TELEOPERATION
# ============================================================

def teleoperate(env):

    # Initialize the ManiSkill viewer first.
    env.render()

    # Initialize Pygame.
    pygame.init()

    pygame.display.set_caption(
        "XArm6 Teleoperation Controls"
    )

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    clock = pygame.time.Clock()

    font = pygame.font.Font(None, 23)

    action_shape = env.action_space.shape

    if action_shape != (7,):

        raise ValueError(
            f"Expected action shape (7,), got {action_shape}"
        )

    # Initial gripper state.
    gripper_command = GRIPPER_OPEN

    # Track whether the episode has ended.
    episode_done = False

    # Terminal display timer.
    last_position_print = 0

    running = True

    print("\n==========================================")
    print("          XARM6 TELEOPERATION")
    print("==========================================")

    print("\nARM CONTROLS:")

    print("Joint 1: Q / A")
    print("Joint 2: W / S")
    print("Joint 3: E / D")
    print("Joint 4: R / F")
    print("Joint 5: T / G")
    print("Joint 6: Y / H")

    print("\nGRIPPER:")

    print("C = OPEN")
    print("O = CLOSE")

    print("\nOTHER:")

    print("ENTER = RESET")
    print("ESC = QUIT")

    print("\nControl frequency:", CONTROL_FREQ, "Hz")

    print("==========================================\n")

    print("\nWaiting for keyboard commands...")

    # ========================================================
    # MAIN CONTROL LOOP
    # ========================================================

    while running:

        reset_requested = False

        # ----------------------------------------------------
        # PROCESS KEYBOARD EVENTS
        # ----------------------------------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    running = False

                elif event.key in (
                    pygame.K_RETURN,
                    pygame.K_KP_ENTER
                ):

                    reset_requested = True

                elif event.key == pygame.K_c:

                    gripper_command = GRIPPER_OPEN

                    print("\nGripper opening...")

                elif event.key == pygame.K_o:

                    gripper_command = GRIPPER_CLOSE

                    print("\nGripper closing...")

        if not running:
            break

        # ----------------------------------------------------
        # MANUAL RESET
        # ----------------------------------------------------

        if reset_requested:

            print("\nResetting environment...")

            env.reset()

            gripper_command = GRIPPER_OPEN

            episode_done = False

            last_position_print = 0

            print("Environment reset successfully.")

            continue

        # ----------------------------------------------------
        # GENERATE ROBOT ACTION
        # ----------------------------------------------------

        # Start with zero velocity for every joint.
        action = np.zeros(
            action_shape,
            dtype=np.float32
        )

        # Only accept arm commands if the episode is active.
        if not episode_done:

            keys = pygame.key.get_pressed()

            # Six independent arm velocity commands.
            for joint_idx, (positive_key, negative_key) in enumerate(JOINT_KEYS):

                speed = JOINT_SPEEDS[joint_idx]

                if keys[positive_key] and not keys[negative_key]:

                    action[joint_idx] = speed

                elif keys[negative_key] and not keys[positive_key]:

                    action[joint_idx] = -speed

            # Gripper position target.
            action[-1] = gripper_command

            # ------------------------------------------------
            # STEP SIMULATION
            # ------------------------------------------------

            obs, reward, terminated, truncated, info = env.step(action)

            # Detect episode completion.
            if check_episode_done(terminated, truncated):

                episode_done = True

                print("\n\nEpisode finished.")

                print("Press ENTER when you want to reset.")

        # ----------------------------------------------------
        # RENDER ENVIRONMENT
        # ----------------------------------------------------

        env.render()

        # ----------------------------------------------------
        # UPDATE TERMINAL JOINT POSITIONS
        # ----------------------------------------------------

        current_time = time.monotonic()

        if current_time - last_position_print >= POSITION_PRINT_INTERVAL:

            print_joint_positions(env)

            last_position_print = current_time

        # ----------------------------------------------------
        # UPDATE PYGAME DISPLAY
        # ----------------------------------------------------

        update_display(

            screen,

            font,

            env,

            gripper_command,

            episode_done

        )

        # ----------------------------------------------------
        # CONTROL LOOP FREQUENCY
        # ----------------------------------------------------

        clock.tick(CONTROL_FREQ)

    # ========================================================
    # CLEANUP
    # ========================================================

    print("\n\nClosing teleoperation...")

    pygame.quit()


# ============================================================
# MAIN
# ============================================================

def main():

    env = make_env()

    try:

        teleoperate(env)

    finally:

        env.close()

        pygame.quit()

        print("\nTeleoperation finished.")


if __name__ == "__main__":

    main()
