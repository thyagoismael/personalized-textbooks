# 6. Driven Coupled Systems: Exciting One Mode at a Time

Bolt a small motor with an unbalanced rotor to one of two coupled masses and slowly raise its speed. The response is quiet, then at one speed both masses shake hard in phase; faster, quiet again; then at a slightly higher speed they shake hard in opposite phase. Two resonances, one per normal mode, each with its mode shape. This is the driven version of everything so far, and it is how real structures meet trouble: not "the" resonance frequency, but a list of them, each with a pattern, each excitable or not depending on where and how the force is applied. Damping returns here, because it alone limits the peak heights.

## Modal coordinates with a drive

Add external forces F₁(t), F₂(t) and light viscous damping to the bench system. In physical coordinates the equations are coupled; in normal coordinates q_s = (x₁ + x₂)/2 and q_a = (x₁ − x₂)/2 they separate, each becoming a driven damped oscillator of the previous sprint:

$$q_s'' + 2\gamma q_s' + \omega_s^2 q_s = (F_1 + F_2)/(2m)$$
$$q_a'' + 2\gamma q_a' + \omega_a^2 q_a = (F_1 - F_2)/(2m)$$

(assuming equal damping on both masses, so damping also decouples — a common and usually fair approximation, called proportional damping). Definitions: **modal force** is the projection of the applied forces onto a mode shape; here (F₁ + F₂)/2 drives the symmetric mode and (F₁ − F₂)/2 drives the antisymmetric. A mode responds only to its modal force. Push both masses equally in phase and the antisymmetric modal force is zero: that mode stays silent at any drive frequency, even its own resonance. Push them in antiphase and the symmetric mode is silent. Push only mass 1 and both modal forces are F/2: both resonances appear, as in the opening motor experiment.

Each modal coordinate then follows the driven-oscillator results: steady amplitude = (modal force amplitude)/(m × √((ω_mode² − ω²)² + (2γω)²)) with the usual phase lag, peaking near ω = ω_mode with height set by Q = ω_mode/(2γ). The physical motion is x₁ = q_s + q_a, x₂ = q_s − q_a. Near ω_s, q_s dominates and masses move in phase; near ω_a, q_a dominates and they move in antiphase; between the peaks the two contributions partially cancel on one mass — the origin of the quiet zone, and of **antiresonance**, where a chosen point barely moves despite strong driving elsewhere.

## Worked check 1: two peaks, numbers

Bench system with damping b = 0.10 N·s/m on each mass: γ = b/(2m) = 0.10 s⁻¹. Q_s = ω_s/(2γ) = 10/0.20 = 50; Q_a = 10.95/0.20 ≈ 55. Drive mass 1 only, F₁ = F₀ cos(ωt), F₀ = 1.0 N. Modal force amplitude for each mode: F₀/(2m) = 1.0 s⁻² in the q equations (units: acceleration). At ω = ω_s, q_s amplitude ≈ (F₀/(2m))/(2γω_s) = 1.0/(0.20 × 10) = 0.50 m. That is enormous — the linear model is screaming that real springs would yield or hit stops long before; treat the number as "50 times the static modal deflection" and a design failure, not a literal prediction. The antisymmetric contribution at ω = 10 is off-resonance: denominator √((120 − 100)² + (2×0.1×10)²) ≈ 20, amplitude ≈ 1.0/20 = 0.05 m, ten times smaller. So x₁ ≈ 0.55, x₂ ≈ 0.45 m in phase-ish: symmetric mode dominant, as expected. Bandwidth of each peak: Δω ≈ 2γ = 0.20 rad/s, far narrower than the splitting 0.95 rad/s, so the peaks are cleanly resolved. If damping were ten times larger, γ = 1.0, bandwidth 2.0 rad/s would exceed the splitting and the two peaks would merge into one broad hump — modes still exist, but you could no longer resolve them by shaking. Resolved peaks need Q larger than roughly ω/Δω ≈ 11 here.

## Worked check 2: the tuned mass damper idea

Attach a small auxiliary mass-spring (an absorber) to a vibrating machine, tuned so the absorber's own frequency equals the machine's problem frequency. The combined system is two coupled oscillators; its modes split to either side of the original frequency, and at the original frequency the machine mass sits near an antiresonance: the absorber shakes hard, the machine barely moves. This is the **tuned mass damper** used on skyscrapers (Taipei 101's 660-tonne pendulum), bridges, and washing machines. Design trade-off, visible from the mode picture: the absorber creates two new resonances flanking the protected frequency, so if the machine speed drifts, it can land on one of them and shake worse than before. Adding damping in the absorber softens both peaks at the cost of a shallower antiresonance. Every vibration textbook's absorber chart is Topic 3's level repulsion with damping added.

Selection rules matter in practice. A wind load pushing a whole building facade roughly uniformly has a large modal force on the fundamental sway mode and small on higher modes with sign-changing shapes (pushes cancel). An earthquake shaking the base excites modes according to their base participation. A motor mounted exactly at a mode's node cannot excite that mode — sometimes a gift (mount sensitive equipment at a node of the troublesome mode), sometimes a trap (a sensor at a node is blind to that mode; the structure can be shaking in a pattern your instrument cannot see).

> **Misconception:** "Resonance means the whole system shakes maximally everywhere." At a modal resonance the shape is the mode shape: nodes stay still while antinodes shake. A point can be quiet at resonance, and a sensor there reports calm during a dangerous vibration. Where you measure is part of the measurement.

## Transients and build-up

Switch on a resonant drive and amplitude builds with time constant 1/γ (previous sprint), here 10 s — slow, because Q is high. Switch it off and the mode rings down at its own frequency. Drive slightly off a mode and you get beats between drive and mode during build-up. With two modes close together and a drive between them, the transient contains both mode frequencies plus the drive; waiting several 1/γ is the only cure, or measuring with that in mind. High Q buys sharp selectivity and pays with slow response, the same trade-off as before, now per mode.

## Exercises

Calculation (solutions at the end):

1. Bench system, γ = 0.10 s⁻¹. Find Q_s, Q_a, and each peak bandwidth Δω and Δf.
2. F₁ = F₂ = 1.0 cos(ωt) N. Modal forces? Which resonance appears in a frequency sweep?
3. F₁ = −F₂ = 1.0 cos(ωt) N. Same questions.
4. Drive mass 1 only, F₀ = 0.20 N, γ = 0.10. Estimate q_s amplitude at ω = ω_s and q_a amplitude there. Hence x₁, x₂ amplitudes roughly.
5. What γ makes bandwidth equal to splitting Δω = 0.95 rad/s? Corresponding Q_s?
6. Absorber: machine mode at 12 rad/s, absorber tuned to 12, coupling splits modes to 11 and 13 rad/s. At what drive frequency is the machine quietest, and what happens if machine speed rises 10%?
7. Drive at ω far below both modes, F₁ = 1.0 N static. Find static x₁, x₂ by solving spring statics or modal statics (q = modal force/(m ω_mode²)-style; be careful with factors — use physical statics as check).
8. Ring-down: γ = 0.10 s⁻¹, initial modal amplitude 0.10 m. Amplitude after 10 s and after 30 s?

Essay:

1. Explain antiresonance and the tuned mass damper to a building manager: why does adding a swinging mass make the building move less, and what is the catch?
2. A vibration sensor on a machine shows nothing alarming, yet a bracket keeps cracking. Use mode shapes and nodes to explain, and say where you would move or add sensors.
3. Why do uniform loads excite mainly the fundamental mode of a structure, and what kind of load would excite a higher mode strongly?

### Solutions

1. Q_s = 50, Q_a ≈ 55. Δω = 2γ = 0.20 rad/s both, Δf = 0.032 Hz.
2. Modal forces: symmetric (F₁+F₂)/(2m) amplitude 2/(1.0) = 2.0 s⁻²; antisymmetric zero. Only the ω_s = 10 rad/s peak.
3. Symmetric zero; antisymmetric amplitude 2.0 s⁻². Only ω_a = 10.95 rad/s peak.
4. Modal force amplitude F₀/(2m) = 0.20 s⁻². q_s at resonance: 0.20/(2γ ω_s) = 0.20/2.0 = 0.10 m. q_a off-resonance: 0.20/20 = 0.010 m. x₁ ≈ 0.11, x₂ ≈ 0.09 m, roughly in phase.
5. 2γ = 0.95, γ = 0.475 s⁻¹. Q_s = 10/(0.95) ≈ 10.5. Peaks merge around here.
6. Quietest near 12 rad/s (antiresonance between split modes). +10% gives 13.2 rad/s, near the upper mode at 13: worse shaking than no absorber, unless absorber damping is added.
7. Statics: coupling spring and wall springs: equations 55x₁ − 5x₂ = 1.0; −5x₁ + 55x₂ = 0. From second, x₂ = x₁/11. Then 55x₁ − 5x₁/11 = 1.0, x₁ ≈ 0.0183 m, x₂ ≈ 0.00167 m. Small, in phase, no drama far below resonance.
8. Amplitude ∝ e^(−γt): after 10 s, 0.10 e^(−1) = 0.037 m; after 30 s, 0.10 e^(−3) = 0.0050 m.

## Summary

Driving a coupled system drives each normal mode through its modal force; response peaks at each normal frequency with that mode's shape, height set by Q, width by damping, and antiresonances appear between peaks. Force placement selects modes; nodes are blind spots for both driving and sensing. You can now predict sweep response, explain tuned mass dampers, and place sensors sensibly. Forward: Topic 7 lets the number of oscillators grow without bound, turning modes into waves on a string.
