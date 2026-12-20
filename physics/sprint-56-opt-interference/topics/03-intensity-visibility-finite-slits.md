# Topic 3 — Intensity, Visibility, and Finite Slit Width

Look closely at a real double-slit pattern and two things stand out. The fringes are not equally bright across the screen; the whole pattern fades with distance from the centre. And the dark bands may be grey rather than black. Both facts carry information. The fade reveals the width of each slit. The greyness measures how good the interference is. Engineers quantify that with **visibility**, and it becomes the diagnostic number for every interferometer, from a school bench to a gravitational-wave detector. This topic turns the position rules of Topic 2 into a full intensity description.

## The cos² pattern

For two equal slits, Topic 1 gave I = 4I₀ cos²(δ ÷ 2), where I₀ is the intensity from one slit alone at that point and δ = 2πd sin θ ÷ λ. Substituting:

$$ I(θ) = I_max cos²(π d sin θ ÷ λ) $$

where I_max = 4I₀ is the central maximum intensity. Maxima at d sin θ = mλ, minima halfway, exactly as before. Between them intensity follows a squared cosine. Halfway in angle between a maximum and the next minimum, intensity is half of maximum. The fringes have soft edges. Any measurement of fringe position should use the peak or the minimum, or fit the whole curve, not judge an edge by eye.

A **phasor** diagram makes this visual. Represent each wave as an arrow whose length is amplitude and whose angle is phase. Add arrows tip to tail. Aligned arrows give maximum resultant; opposed arrows cancel; intermediate angles give intermediate lengths. Phasors become essential with many slits and gratings, where adding cosines directly is painful. For two beams the phasor picture and the cos² formula say the same thing.

## Visibility: how good are the fringes?

**Fringe visibility**, also called contrast, is defined by:

$$ V = (I_max − I_min) ÷ (I_max + I_min) $$

V = 1 means black minima, perfect contrast. V = 0 means uniform illumination, no fringes at all. Intermediate values mean grey minima. Visibility drops when beam intensities are unequal, when polarisations are misaligned, when the source is extended, when wavelengths spread, or when vibration smears the pattern during exposure. Each cause has a different cure, so measuring V and testing which knob restores it is real troubleshooting, not decoration.

For unequal beams with intensity ratio r = I₂ ÷ I₁, visibility is V = 2√r ÷ (1 + r). Check: r = 1 gives V = 1. r = 0.25 gives V = 2 × 0.5 ÷ 1.25 = 0.80. Even a 4:1 intensity imbalance keeps 80% contrast. That is forgiving, and useful: you do not need perfect beam balance for good fringes. But r = 0.01 gives V ≈ 0.20, poor. The square root is why amplitude, not intensity, is the natural currency.

Background light also kills visibility. Stray room light adds a constant to both maximum and minimum, leaving the difference unchanged while growing the sum. Darkening the room, baffling stray reflections, and subtracting detector background all raise measured V without touching the interferometer. In bright equatorial daylight through a window, this is often the whole problem.

## Finite slit width and the envelope

Real slits have width a. Each slit alone produces a **single-slit diffraction pattern**: a broad central maximum with minima where:

$$ a sin θ = pλ, p = ±1, ±2, ... $$

Diffraction is treated fully in the next node. Here you need only the envelope idea. The double-slit pattern is the fine cos² fringes multiplied by the broad single-slit envelope. Brightness falls with θ following the envelope. Where an envelope minimum coincides with a fringe maximum, that order is missing. **Missing orders** occur when d ÷ a is a whole number. If d = 3a, orders m = ±3, ±6, and so on are absent, because the envelope is zero there.

Numbers make this concrete. Slits of width a = 0.05 mm, separation d = 0.25 mm, λ = 550 nm, L = 1.0 m. Fringe spacing Δy = 2.2 mm from Topic 2. Envelope first minimum at y = λL ÷ a = 550 × 10⁻⁹ × 1.0 ÷ 0.05 × 10⁻³ = 11 mm. So about five fringes each side sit inside the central envelope, m = −4 to +4 bright, with m = ±5 missing since d ÷ a = 5. Counting fringes inside the envelope measures d ÷ a without a microscope. That is a standard laboratory trick and a good check on a manufacturer's slit specification.

Narrower slits give a wider envelope and more visible fringes, but pass less light. Wider slits are brighter with fewer fringes. Every design trades photons against pattern extent. Lasers ease the trade by providing many photons in a narrow beam; LED setups must compromise.

## Many beams, briefly

With N slits, phasors add to give much sharper maxima. Peak intensity scales as N², width shrinks as 1 ÷ N, total power scales as N, consistent with energy conservation. That is the diffraction grating, next node, and also the Fabry–Pérot etalon, Topic 8, where many reflected beams interfere. The two-beam cos² is the broad, forgiving limit. Precision instruments usually want sharp fringes, so they use many beams or long path differences. The price is stricter coherence and stability demands.

Detector response matters too. Your eye judges brightness roughly logarithmically, so grey minima look darker than a photodiode reports. A phone camera applies automatic exposure and tone mapping, distorting ratios. For quantitative visibility, use fixed exposure, raw values if available, and subtract a dark frame. Otherwise you are measuring the camera's software, not the light.

> **Misconception:** "Grey minima mean the theory is wrong or the slits are dirty." Usually neither. Grey minima are predicted whenever beams are unequal, background light is present, polarisations differ, or coherence is partial. Measure V, then change one suspected cause at a time. Dirt scatters light and can contribute, but it is rarely the first explanation to test.

## Measuring intensity honestly

A phone photograph is not a photometer. Automatic exposure rescales brightness between shots, tone mapping compresses highlights, and JPEG compression invents steps in smooth gradients. For visibility work, fix exposure and sensitivity, avoid saturation at maxima, include a dark frame with the source blocked, and subtract it. Check linearity by photographing the same pattern at two exposure times; ratios should survive. A cheap photodiode with a multimeter, scanned across the pattern on a ruler, often beats a camera for quantitative work, because its response is linear over decades. Whichever detector you use, report how background was handled. Visibility numbers without that statement cannot be compared between setups. This is the same discipline as the error budget in Topic 8, applied at bench scale: the instrument includes its readout, and the readout can lie smoothly and convincingly.

## Worked examples

**Example 1 — visibility from measurements.** A photodiode reads I_max = 8.0 units and I_min = 1.0 unit, background already subtracted. V = (8.0 − 1.0) ÷ (8.0 + 1.0) = 0.78. Good fringes, not perfect. If background of 0.5 units had not been subtracted, readings would be 8.5 and 1.5, giving V = 0.70. Same light, worse number. Check: background hurts V exactly as the formula predicts.

**Example 2 — missing order.** d = 0.30 mm, a = 0.10 mm. d ÷ a = 3, so orders m = ±3, ±6 are missing. Inside the central envelope, bright orders are m = −2, −1, 0, 1, 2: five fringes. Check with positions at λ = 600 nm, L = 1.0 m: fringe spacing 2.0 mm, envelope minimum at λL ÷ a = 6.0 mm, which is exactly the m = 3 position, 3 × 2.0 mm. Consistent.

**Example 3 — intensity between fringes.** At a point where d sin θ = 0.25λ, find I ÷ I_max. I = I_max cos²(π × 0.25) = I_max cos²(45°) = 0.50 I_max. Half maximum a quarter of the way, in path difference, from centre to first minimum. Check limiting cases: 0 gives I_max, 0.5λ gives zero. The curve falls smoothly.

## Calculation exercises

1. I_max = 5.0 units, I_min = 0.50 units. Find V.
2. Beam intensities are in ratio 9:1. Find V and the ratio I_max ÷ I_min.
3. a = 0.04 mm, d = 0.20 mm, λ = 500 nm, L = 1.20 m. Find fringe spacing, envelope first-minimum position, and which orders are missing.
4. At d sin θ = 0.75λ, find I ÷ I_max.
5. Background adds 20% of I_max to every reading. True I_min = 0. What V is measured?
6. How many bright fringes lie inside the central envelope if d ÷ a = 4? List their orders.
7. Two beams have amplitudes 5 and 3 units. Find I_max, I_min in proportional units, and V.
8. A pattern has V = 0.60 and I_max + I_min = 10 units. Find I_max and I_min separately.

## Essay prompts

1. Visibility is a diagnostic. Describe three distinct causes of V below 1 and one test that separates each from the others.
2. Explain missing orders to someone who thinks a missing fringe means a slit is blocked. Use the envelope picture and numbers.
3. Why does peak intensity scale as N² for N slits while total power scales only as N? Where does the accounting balance?

## Solutions

1. V = (5.0 − 0.50) ÷ (5.0 + 0.50) = 4.5 ÷ 5.5 = 0.82.
2. r = 1 ÷ 9. V = 2 × (1 ÷ 3) ÷ (1 + 1 ÷ 9) = 0.60. Amplitudes ratio 3:1, so I_max ÷ I_min = (3 + 1)² ÷ (3 − 1)² = 16 ÷ 4 = 4.
3. Δy = 500 × 10⁻⁹ × 1.20 ÷ 0.20 × 10⁻³ = 3.0 mm. Envelope minimum y = λL ÷ a = 500 × 10⁻⁹ × 1.20 ÷ 0.04 × 10⁻³ = 15 mm. d ÷ a = 5, so m = ±5, ±10 missing. The m = 5 fringe would sit at 15 mm, confirming the overlap.
4. I = I_max cos²(0.75π) = I_max × 0.50. Note symmetry with 0.25λ.
5. Measured I_max = 1.20, I_min = 0.20 in units of true I_max. V = 1.00 ÷ 1.40 = 0.71. Background alone cost 29 points of contrast.
6. Orders m = −3 to +3, seven fringes. m = ±4 missing at the envelope minima.
7. I_max ∝ (5 + 3)² = 64. I_min ∝ (5 − 3)² = 4. V = 60 ÷ 68 = 0.88.
8. Difference = 0.60 × 10 = 6.0. Solving, I_max = 8.0, I_min = 2.0 units.

## Summary

Two-beam intensity follows I = I_max cos²(πd sin θ ÷ λ), soft-edged and periodic. Visibility V = (I_max − I_min) ÷ (I_max + I_min) quantifies contrast and diagnoses imbalance, background, polarisation, and coherence problems. Finite slit width imposes a single-slit envelope with minima at a sin θ = pλ, producing missing orders when d ÷ a is an integer. Many beams sharpen fringes as N² peak intensity at fixed total power.

**What you can now do:** compute intensity anywhere in the pattern, measure and interpret visibility, predict missing orders, and count envelope fringes to infer slit geometry.

Forward link: Topic 4 asks when fringes exist at all. Coherence sets the limits on source size, bandwidth, and path difference.
