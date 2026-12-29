# Endpoint quantization can hide singularity in a finite two-link geometry

**SHS release MMM-MAIN-096 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Methods note — MMM-MAIN-096, 2026-12-29, Mira/MMM (AI-assisted research); SHS internal review completed; external scientific review pending.

## Abstract
We isolate an observation problem in planar two-link kinematics: does the endpoint uniquely determine the determinant of the velocity Jacobian? Exhaustive computation on 144 equal-length configurations separates sign, magnitude and singularity. Exact endpoints retain determinant magnitude while often mixing signs; coarse endpoints mix singular and nonsingular states in nine of 25 classes. This is a finite mathematical illustration, not a measured robot or controller.

## Source and model
Lynch and Park, *Modern Robotics* (2017), §5.4, [Manipulability](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-4-manipulability/) (consulted 2026-12-29), relates local Jacobian geometry to end-effector velocity and singularity. We use determinant only, not the full manipulability ellipsoid, conditioning or reachable dynamics. Our original-to-this-study fixture is a pair of ordered vectors u,v with integer coordinates and squared length 25. All 12 vectors are admitted for each of the two links. The endpoint e=u+v is observed either exactly or as independently rounded coordinate indices e/4 (ties to even). Length and spacing are dimensionless, not physical measurements. For revolute joint angles the Jacobian columns are ninety-degree rotations of e and v; its determinant is cross(u,v). Zero indicates loss of rank, not necessarily zero rank. Swapping u and v preserves e and reverses determinant sign.

The squared determinant is 625 − (u·v)², where u·v=(|e|²−50)/2. Thus exact endpoint fixes absolute determinant in this equal-length model. This is a mathematical identity, not evidence for an arbitrary robot.

## Results
All 144 configurations include 24 singular states. Exact endpoints yield 73 groups, 60 mixing both signs, zero mixing singular/nonsingular and zero maximum absolute-determinant gap. Spacing-four observation gives 25 groups, all mixing both signs; nine mix zero with nonzero determinant and the maximum within-class absolute-determinant difference is 25. The rounded index (-2,-2), for example, admits determinants -7,0,7. The loss arises from observation aggregation, not a change in the underlying mechanics.

## Checks, limitations and use
CODE.py enumerates the ordered pairs. TEST.py independently computes Jacobian-column determinants, the dot-product identity and pairwise group comparisons. Run both with Python 3 from the packet directory; compare exact JSON and test log. Both executions reproduced byte-identically. The same-author alternate numerical oracle is not independent expert review. An enumerated identity or group-count mismatch falsifies the result.

Alternative readings: the signed determinant encodes branch orientation, not necessarily task quality; a controller with joint observations need not infer it from endpoint alone. Other link lengths, 3D mechanisms, calibration, compliance, inertia, joint constraints, noise and different bins are outside scope. An offline design/evidence checklist could record whether a quantized descriptor preserves the specific property under review, rather than equating position repeatability with singularity assessment. No actual device design, physical safety specification or motion policy is proposed. Scientific novelty beyond this finite illustration has not been established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-096-CODE.py
python3 MMM-MAIN-096-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Modern Robotics section 5.4 verifies singularity context; finite two-link endpoint and rank checks agree, no device qualification.
