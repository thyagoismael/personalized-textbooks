# Topic 8 — Visualising Simulations: Seeing the Physics in the Numbers

A simulation produces numbers — gigabytes of them. Visualisation is the compression of those numbers into pictures a human can reason about, and like every compression it can preserve the physics or destroy it. Done well, visualisation is a diagnostic instrument: it reveals instability, boundary errors, and unphysical behaviour faster than any table of statistics. Done carelessly, it manufactures patterns from noise, hides artefacts behind smoothing, and persuades with colour what the data never said. This final topic treats visualisation as part of the scientific method, not decoration after it.

## What to plot: fields, particles, and histories

Three families of simulation output need three families of pictures. **Field data** (temperature, pressure, velocity on a grid) suit colour maps, contour lines, and vector glyphs: arrows for velocity, streamlines for flow structure. **Particle data** (MD positions) suit scatter plots, snapshots, and derived distributions such as the radial distribution function g(r), which compresses a liquid's structure into one curve whose peaks mark neighbour shells. **Time histories** (energy, temperature, a probe signal) suit line plots, where drift, oscillation, and noise are immediately visible. The first decision is always which reduction preserves the phenomenon of interest: a vortex is obvious in streamlines and invisible in a table of velocity components; energy drift is obvious in a history plot and invisible in a beautiful snapshot.

Derived quantities often matter more than raw ones. Vorticity exposes rotation that velocity hides; temperature gradient exposes boundary layers; mean-squared displacement exposes diffusion regimes. Visualising a derived field is a hypothesis about where the physics lives, and plotting several reductions of the same data is a cheap form of cross-examination.

## Colour, scale, and honesty

Colour maps carry quantitative claims. A perceptually uniform map (such as viridis) makes equal data steps look like equal colour steps; rainbow maps create false boundaries where hue changes rapidly and hide real variation where it does not, and they fail for colour-blind readers. The colour scale's limits are an editorial decision with scientific consequences: clipping the scale saturates extremes and can hide a blow-up in progress, while an auto-scaled frame-by-frame animation makes a decaying field look constant by renormalising every frame. Honest practice: fix scales across compared panels and animation frames, state limits, mark saturated regions, and prefer linear scales unless the data genuinely span decades — in which case say so on the axis. Logarithmic scales reveal structure across orders of magnitude (spectra, error convergence) and conceal absolute differences; both properties must be intended, not accidental.

Resolution in the picture must not exceed resolution in the data. Smooth interpolation between coarse grid points invents gradients; a contour plot of a 20 × 20 field rendered at photographic smoothness claims knowledge the simulation does not have. Showing grid points, or at least stating grid resolution in the caption, keeps the picture honest. The same applies in time: an animation interpolated between sparse snapshots can hide oscillation or instability between frames.

## Visualisation as diagnostics

The fastest bug detector in simulation is looking at the solution. Checkerboard instability (Topic 4) announces itself as grid-scale zigzag. Boundary errors announce themselves as layers, reflections, or asymmetries hugging the domain edge. Insufficient equilibration in MD shows as drifting structure; a thermostat fighting the physics shows as unnatural uniformity. Energy history plots expose integrator drift (Topic 2's spiralling oscillator is unmistakable in phase space, x against v, where correct motion is a closed ellipse and Euler's is an outward spiral). Phase-space plots deserve emphasis: for oscillatory and orbital systems they reveal qualitative correctness — closed curves, islands, chaotic seas — that time series conceal. A Poincaré section, sampling the state once per period, compresses long-time dynamics into a single revealing picture.

Quantitative diagnostics should accompany pictures: norms, extrema, conserved quantities, spectra. A picture suggests; a number confirms. The workflow is iterative — plot, notice, measure, refine, plot again — and the noticing step is irreducibly human, which is why visualisation skill is scientific skill.

## Animation and interaction

Animation adds the time dimension that steady pictures lack: vortex shedding, wave propagation, folding pathways, and instability growth are processes, and motion perception is exquisitely sensitive to them. The risks mirror the benefits: playback speed distorts timescale intuition (state the simulated time per frame), frame renormalisation hides decay, and smooth motion persuades even when the underlying steps are unstable. Interactive exploration — rotating a three-dimensional field, slicing with a movable plane, probing values — turns visualisation into interrogation, letting the analyst test whether a feature survives a change of viewpoint or slice. Slicing deserves note: volume rendering of three-dimensional data is beautiful and ambiguous, while a well-chosen two-dimensional slice is quantitative. Use volume views for orientation, slices for evidence.

## Data volume and reduction

Output strategy is set by arithmetic. A 256³ field is about 134 megabytes per snapshot (Topic 1); saving every step of a 10⁵-step run is about 13 terabytes. Practical simulations therefore save snapshots at intervals, compute diagnostics on the fly, and increasingly perform **in situ** analysis — extracting features, statistics, and pictures during the run, storing reductions instead of raw fields. The decisions are irreversible: what is not saved cannot be plotted later. Planning output — which fields, which slices, which probes, at what cadence — belongs in the simulation design, driven by the questions the run must answer. Lossy compression of field data is acceptable when its error is quantified and below the simulation's own error budget; unquantified, it is another uncontrolled approximation.

## Communicating results

A simulation figure in a report or paper must stand alone: axes labelled with units, colour bar with limits, caption stating model, resolution, and what is shown, and uncertainty indicated where a curve claims a measurement. Comparison panels share scales. Difference plots (simulation minus reference) expose error structure that side-by-side pictures hide. The standard is reproducibility of interpretation: a reader should be able to tell what was computed, at what fidelity, and what conclusion the figure does and does not support. Beauty is welcome — it aids attention and memory — but it is subordinate to not misleading.

```python
import numpy as np
import matplotlib.pyplot as plt

# Phase-space diagnostic: explicit Euler spirals, Verlet closes
x, v, h = 1.0, 0.0, 0.1
xs, vs = [x], [v]
for step in range(628):
    x, v = x + h * v, v - h * x   # explicit Euler, old values
    xs.append(x); vs.append(v)
plt.plot(xs, vs)
plt.xlabel("x"); plt.ylabel("v")
plt.axis("equal"); plt.show()
# An outward spiral: energy growth visible at a glance.
```

> **Misconception:** Visualisation is presentation, applied after the science is done. In practice it is an instrument used throughout: choosing reductions, spotting artefacts, deciding refinements, and testing interpretations. A misleading colour scale or auto-renormalised animation can invert a conclusion, and a well-chosen diagnostic plot can find a bug that weeks of statistics missed. The picture is part of the measurement chain and must be calibrated like any other part.

## Worked examples

**Example 1 — Fixed versus auto scales.** A diffusing temperature peak decays from 100 °C to 10 °C over an animation. With per-frame auto-scaling, every frame shows a saturated red peak: the field looks stationary. With a fixed 0–100 °C scale, the peak visibly fades through orange to blue. Same data, opposite impressions. The fixed scale is the honest default; auto-scaling is legitimate only when shape, not amplitude, is the claim, and then the changing limits must be displayed.

**Example 2 — Points per wavelength, seen.** A wave field with 3 points per wavelength plotted with smooth interpolation looks like a clean sine wave — the interpolation invents the smoothness. Plotting the actual grid values as markers reveals how little the simulation knows, and the numerical dispersion of Topic 5 becomes plausible. Caption discipline ("grid Δx = 1 cm, about 3 points per wavelength at 10 kHz") prevents the picture from overclaiming.

**Example 3 — Output planning.** A three-dimensional run has a 512³ grid (about 1.07 gigabytes per double-precision field), five fields, and 20,000 steps. Saving all fields every step: 5 × 1.07 GB × 20,000 ≈ 107 terabytes — absurd. Saving two fields every 100 steps: 2 × 1.07 × 200 ≈ 428 gigabytes — feasible but heavy. Saving two-dimensional slices (512², about 2 megabytes) every 10 steps plus full fields every 1000 steps: about 4 gigabytes of slices and 107 gigabytes of fields. The plan follows from the questions: slices for dynamics, rare full fields for restart and three-dimensional analysis.

## Exercises

1. A colleague's animation of a decaying oscillation looks constant-amplitude. Name the likely visualisation error and the fix.
2. Sketch (describe) phase-space plots for: (a) a correct harmonic oscillator; (b) explicit Euler; (c) a damped oscillator; (d) a chaotic pendulum sampled stroboscopically.
3. A colour map shows a sharp boundary in a temperature field. Give two visualisation artefacts that could create it and a test for each.
4. Output planning: 128³ grid, three fields, 8 bytes per value. Snapshot size? Storage for 500 snapshots? For 500 two-dimensional slices instead?
5. Why are difference plots (simulation minus reference) more informative than side-by-side panels for assessing error? What scale choice makes them honest?
6. A volume rendering of a turbulent flow is used as evidence for a vortex structure. Critique and propose a quantitative alternative.

### Solutions

1. Per-frame auto-scaling of the colour (or axis) limits renormalises each frame, hiding decay. Fix the scale across all frames to the initial range and state it; display simulated time per frame.
2. (a) A closed ellipse, retraced forever. (b) An outward spiral, radius growing each period. (c) An inward spiral approaching the origin. (d) A scattered, structured cloud (Poincaré section) filling a region rather than a curve — the signature of chaos, possibly with islands of regular motion.
3. Artefact one: rainbow colour map hue discontinuity creating a false edge — test by replotting with a perceptually uniform map. Artefact two: colour-scale clipping saturating one side — test by widening limits and checking whether the boundary moves. A real physical boundary survives both tests and appears in a line profile of raw values.
4. 128³ ≈ 2.1 × 10⁶ points; three fields × 8 bytes = 24 bytes per point, so about 50 megabytes per snapshot. 500 snapshots: about 25 gigabytes. Slices: 128² × 24 bytes ≈ 0.39 megabytes each, 500 slices about 0.2 gigabytes.
5. Side-by-side panels force the eye to subtract, which it does poorly, especially under colour maps; a difference plot shows error magnitude and structure directly, revealing systematic patterns (boundary layers, phase shifts) invisible otherwise. Honesty requires a diverging colour scale centred at zero with symmetric, stated limits, shared across comparisons.
6. Volume rendering depends on transfer function (opacity and colour assignments) chosen by the analyst; structures can be created or hidden by those choices, and depth is ambiguous. Quantitative alternatives: slices of vorticity or a vortex-identification criterion (such as Q) with fixed scales, line profiles through the structure, and integrated quantities (circulation) with convergence checks. Use the volume view for orientation, the slices and numbers as evidence.

## Essay prompts

1. "The picture is part of the measurement chain and must be calibrated." Develop this claim: identify calibration choices in colour, scale, interpolation, and animation, and propose a checklist a simulation group could enforce before figures leave the building.
2. In situ analysis stores reductions instead of raw fields, deciding during the run what future questions can be asked. Discuss the scientific risks and benefits as data volumes grow, and how you would decide what to save for a flagship simulation.
