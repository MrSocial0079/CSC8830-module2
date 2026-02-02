# Vision-Based Metric Estimation Using Camera Calibration

This project demonstrates how intrinsic camera parameters can be estimated
from a planar calibration pattern and subsequently used to recover real-world
object dimensions from a single image.

## Workflow
1. Intrinsic parameters are estimated using a checkerboard pattern.
2. Perspective geometry is applied to convert pixel measurements into metric units.
3. An experimental setup validates the measurement accuracy.

## Directory Layout
- data/board_photos: calibration images
- data/scene_photos: object image
- outputs/: saved calibration and measurement results
- src/: source code

## Execution
1. Run `estimate_intrinsics.py`
2. Run `run_experiment.py`

## Notes
Images are excluded from the repository due to size and must be added locally.