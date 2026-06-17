# CSC 8830 — Module 2: Vision-Based Metric Estimation Using Camera Calibration

> **Course:** CSC 8830 · Computer Vision
> > **Topic:** Camera Calibration & Real-World Metric Estimation
> >
> > ## Overview
> >
> > This module demonstrates how intrinsic camera parameters can be estimated from a planar calibration pattern and subsequently used to recover real-world object dimensions from a single image. The pipeline covers the full workflow from checkerboard corner detection through distortion correction to distance and size measurement.
> >
> > ## Repository Structure
> >
> > ```
> > CSC8830-module2/
> > ├── Module2 camera calibration/
> > │   ├── src/                    # Core calibration and measurement scripts
> > │   ├── outputs/                # Calibration results, annotated images
> > │   ├── README.md               # Module-level documentation
> > │   └── test_cameras.py         # Camera validation tests
> > └── Module3                     # Follow-on module notes / starter file
> > ```
> >
> > ## Concepts Covered
> >
> > **Camera Calibration**
> > - Estimating the intrinsic camera matrix (focal length, principal point)
> > - - Computing radial and tangential lens distortion coefficients
> >   - - Using OpenCV's `calibrateCamera()` with checkerboard patterns
> >    
> >     - **Metric Estimation**
> >     - - Recovering real-world measurements from pixel coordinates
> >       - - Perspective projection and the pinhole camera model
> >         - - Undistorting images for accurate measurement
> >          
> >           - ## Getting Started
> >          
> >           - ### Prerequisites
> >          
> >           - ```bash
> > pip install opencv-python numpy matplotlib
> > ```
> >
> > ### Running the Calibration
> >
> > ```bash
> > cd "Module2 camera calibration/src"
> > python test_cameras.py
> > ```
> >
> > Calibration outputs (camera matrix, distortion coefficients, reprojection error) are saved to the `outputs/` directory.
> >
> > ## Key Results
> >
> > - Intrinsic matrix **K** and distortion vector **d** estimated from checkerboard images
> > - - Reprojection error reported to validate calibration quality
> >   - - Real-world metric measurements recovered from calibrated camera
> >    
> >     - ## Tech Stack
> >    
> >     - | Tool | Purpose |
> >     - |------|---------|
> >     - | Python 3 | Core language |
> > | OpenCV | Camera calibration, image processing |
> > | NumPy | Matrix operations |
> > | Matplotlib | Visualization of results |
> >
> > ## References
> >
> > - Zhang, Z. (2000). *A Flexible New Technique for Camera Calibration*. IEEE TPAMI.
> > - - OpenCV Camera Calibration: https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html
