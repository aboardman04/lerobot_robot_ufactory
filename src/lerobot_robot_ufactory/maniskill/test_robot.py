import gymnasium as gym
import mani_skill.envs
import pygame

import envs.robot.xarm6_custom.adapterBracketUrdf_Copy_description.urdf.adapterBracketUrdf_Copy


# ============================================================
# ENVIRONMENT CREATION
# ============================================================

env = gym.make(
    "Empty-v1",
    robot_uids="xarm6",
    obs_mode="none",
    render_mode="human",
)

# Initialize environment.
env.reset()

# Initialize Pygame for keyboard input.
pygame.init()

pygame.display.set_caption("XArm6 Robot Simulation")

# Create a small window to capture keyboard input.
screen = pygame.display.set_mode((300, 100))

clock = pygame.time.Clock()

running = True

print("\n================================")
print("      XARM6 SIMULATION")
print("================================")
print("Simulation running...")
print("Press ESC to close.")
print("================================\n")


# ============================================================
# MAIN SIMULATION LOOP
# ============================================================

try:

    while running:

        # Process keyboard events.
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

        if not running:
            break

        # Render simulation.
        env.render()

        # Limit loop frequency.
        clock.tick(30)


finally:

    # Clean up.
    env.close()

    pygame.quit()

    print("\nSimulation closed.")