# Practical Project — PHYS-004 Matrices That Transform a Photograph

This project is optional, for interest and embodiment only: a way to see matrices act on something visible. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Write a small Python program that loads a photograph you took — the shop front, a street in an equatorial town, your own face — and applies matrix transformations: rotation, scaling, shear, reflection, and combinations. Predict each result by hand before running it, verify that composition is matrix multiplication, find the inverse that undoes a distortion, and see eigenvectors as directions stretched without turning. The artifact is transformed images plus a prediction-versus-outcome log: the machinery under computer graphics, image processing, and robotics.

## Physics used

Vectors as coordinates, matrices as linear transformations. Matrix multiplication as composition: A then B equals the single matrix BA, and order matters. Determinants as area scaling — determinant 2 doubles areas, negative flips orientation, zero crushes the image onto a line. Inverses as undoing, solving Ax = b geometrically. Eigenvalues and eigenvectors as special directions; orthogonality when a rotation preserves lengths and angles.

## Materials

- Computer or phone with Python; Pillow and NumPy are free and usually preinstalled or one command away.
- A photograph with clear structure: building with straight edges, tiled floor, or printed grid. Take it yourself, free.
- Notebook for hand predictions before each run.
- Optional graph paper to sketch what a 2×2 matrix does to the unit square first.

## Estimated cost and time

Cost: R$ 0 with a phone or computer you already have. Time: 2–3 hours over one or two sessions; add an hour if Python is new, and count that as part of the value — the skill transfers everywhere.

## Safety limits

Pure computation; you wire nothing, and nothing involves mains electricity, heat, pressure, or moving parts beyond your device's normal use. Realistic hazards are eye strain and sitting too long: break every 30–40 minutes and look at something far away. Back up the original photo before experimenting so an overwrite cannot destroy it.

## Steps

1. Load the photo and note its dimensions. Treat each pixel position as a vector (x, y). Write a function that, given a 2×2 matrix, builds the transformed image by mapping each output pixel back through the inverse matrix — this avoids holes.
2. Apply the identity matrix; confirm the image is unchanged. Then scale x by 2 and y by 0.5, predicting the result first.
3. Apply rotation by 30° (cos θ, sin θ entries), a shear slanting vertical lines, and a reflection. Log prediction versus outcome each time.
4. Compose rotate-then-shear and shear-then-rotate; confirm they differ, then verify that multiplying the matrices in the correct order reproduces each in one step.
5. Invent a distortion matrix, compute its inverse, apply distortion then inverse, and check how well the original returns.
6. Take a symmetric matrix, say diagonal entries 2 and 1 with 0.5 off-diagonal. Compute eigenvalues and eigenvectors, apply it to a grid image, and identify the two directions stretched but not rotated.

## What to observe and record

A log table: matrix, determinant, predicted effect, actual outcome. How the determinant matches the area change, and how a negative determinant mirrors the scene. What a near-zero determinant does — collapse toward a line, inverse useless; that is singularity made geometric. Straight lines staying straight and parallels staying parallel: linearity, visible.

## Expected results

Doubling x while halving y keeps area unchanged (determinant 1) but stretches the scene sideways. Rotation has determinant exactly 1 and preserves lengths. A shear of 0.5 also has determinant 1 yet distorts angles badly — same area, different shape. Rotate-then-shear versus shear-then-rotate should differ visibly, by several degrees of slant. The inverse test restores geometry almost exactly, with slight softness from interpolation. For the symmetric matrix above, eigenvalues near 2.21 and 0.79: one direction stretches about 2.2×, the perpendicular shrinks to about 0.8×, axes aligned with your eigenvectors.

## Troubleshooting

Mostly black or cropped output: canvas too small or coordinates clipped; enlarge the canvas and centre the image before transforming. Rotation the wrong way: image y grows downward, flipping rotation sign versus mathematics convention — a real, instructive discrepancy. Inverse exploding: check the determinant; near zero means information was destroyed and cannot be recovered. Missing libraries: transform a small hand-made grid of points in pure Python; the algebra is identical.

## Harder variation

Rectify a real photo: photograph a rectangular sign or doorway obliquely, mark its four corners, and solve the linear system for the transformation restoring a true rectangle — what phone scanner apps do. Then treat pixel colour as a 3-vector and apply a 3×3 matrix to swap channels, make sepia, or simulate colour blindness, checking that rows summing to 1 preserve brightness. Finally, run principal component analysis on measurements you collect and interpret the leading eigenvector as the dominant pattern.
