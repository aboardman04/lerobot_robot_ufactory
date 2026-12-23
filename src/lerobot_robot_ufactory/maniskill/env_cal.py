"""
Central configuration file for Visual Sim-to-Real calibration.
Changing values here will automatically update all environment files.
"""

import numpy as np

# ==========================================
# 🎨 COLOR SETTINGS (RGB format: 0 to 255)
# ==========================================
def rgb(r, g, b, a=255):
    return [r/255.0, g/255.0, b/255.0, a/255.0]

ROBOT_COLOR      = rgb(26, 26, 48)          # Black
BLOCK_COLOR      = rgb(255, 255, 200)[:3]   # Minty-White (RGB only)
TABLE_COLOR      = rgb(75, 100, 125)        # Blue
BOX_COLOR        = rgb(254, 234, 62)        # Yellow
INSTRUMENT_COLOR = rgb(150, 180, 165)       # Steel/Gray Base Color for Instruments

# ==========================================
# 📷 WRIST CAMERA ALIGNMENT
# ==========================================
WRIST_CAMERA_BASE_POS = (-0.0120, 0.0580, -0.0430)
WRIST_CAMERA_BASE_ROT_RAD = (np.deg2rad(-91.0), np.deg2rad(91.0), np.deg2rad(-26.0))
WRIST_CAMERA_FOV = np.deg2rad(67.0)

# ==========================================
# 📹 OVERHEAD CAMERA ALIGNMENT
# ==========================================
OVERHEAD_CAMERA_BASE_POS = [0.6000, 0.0000, 0.4000]
OVERHEAD_CAMERA_BASE_ROT_RAD = (np.deg2rad(0), np.deg2rad(45), np.deg2rad(180))
OVERHEAD_CAMERA_FOV = np.deg2rad(60.0)

# ==========================================
# ⚙️ WRIST CAMERA HARDWARE V4L2 SETTINGS (/dev/video4)
# ==========================================
V4L2_WRIST_EXPOSURE = 630
V4L2_WRIST_WB = 3483
V4L2_WRIST_BRIGHTNESS = -26
V4L2_WRIST_CONTRAST = 37
V4L2_WRIST_SATURATION = 67

# ==========================================
# ⚙️ OVERHEAD CAMERA HARDWARE V4L2 SETTINGS (/dev/video2)
# ==========================================
V4L2_OVERHEAD_EXPOSURE = 150
V4L2_OVERHEAD_WB = 4600
V4L2_OVERHEAD_BRIGHTNESS = 5
V4L2_OVERHEAD_CONTRAST = 45
V4L2_OVERHEAD_SATURATION = 70
