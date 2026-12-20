# Practical Project — PHYS-026 Resonance Rig: Damping, Q, and a Vibration Absorber

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Build a driven oscillator you can sweep through resonance by hand, measure its quality factor Q two ways, then silence it with a tuned vibration absorber — the trick that keeps buildings and machine mounts from shaking themselves apart.

## Physics used

A damped oscillator obeys m ẍ + c ẋ + k x = F0 cos(ωt). Free decay is exponential; the logarithmic decrement δ = ln(A_n/A_{n+1}) gives Q ≈ π/δ. Under driving, steady amplitude peaks near ω0 = √(k/m), peak height grows with Q, and response phase passes through 90° exactly at resonance. Bandwidth between half-power points satisfies Δω = ω0/Q, a second route to Q. A tuned absorber — small mass on its own spring, natural frequency matched to the drive — can nearly cancel the main mass's motion at that frequency.

## Materials

- Spring and mass from PHYS-025, or a pendulum 0.40–0.60 m long (R$0–15)
- Light support you move rhythmically: hand-held ruler or strip, or a bent-wire hand crank (R$0–10)
- Optional battery drive: small DC toy motor with eccentric weight on two AA cells (R$15–35)
- Paper scale behind the mass, phone slow-motion video, metronome app
- Absorber: second small spring or elastic cord, mass about one tenth of the main mass (R$3–10)
- Optional damping control: card vane on the mass, or a water cup it dips into slightly

## Estimated cost and time

About R$5–50 depending on the motor; the hand-driven version is nearly free. Allow 40 minutes to build, 40 minutes for decay and resonance measurements, and 40 minutes tuning the absorber.

## Safety limits

Any motor must be battery powered at low voltage only — two AA cells, about 3 V — with no live mains, no mains adapters, and no charging while running. Keep fingers, hair, and clothing clear of the eccentric weight and crank. Secure masses so resonance cannot throw them off, keep amplitudes moderate, and keep your face out of the spring's recoil line. Eye protection when cutting wire or strip.

## Steps

1. Measure natural period from 20 free oscillations. Record amplitude each cycle during free decay against the paper scale, using slow-motion video. Plot ln(amplitude) against cycle number; the slope gives δ and Q.
2. Add the card vane or water dip and repeat. Note how Q falls and whether period shifts measurably.
3. Drive the support rhythmically, sweeping frequency slowly from well below resonance to well above at constant drive amplitude. At each frequency wait for steady state and record response amplitude, using the metronome in steps of about 0.05 Hz near the peak.
4. Plot amplitude against drive frequency. Find the peak and half-power bandwidth; compute Q = f0/Δf and compare with the decay value.
5. Watch the phase: below resonance the mass moves with your hand, above against it, at resonance it lags a quarter cycle. Confirm by eye or video frames.
6. Attach the absorber to the main mass. Drive at the original resonance and adjust absorber mass or spring until the main mass nearly stops while the absorber swings strongly. Detune the drive slightly and observe two smaller peaks either side.

## What to observe and record

Record natural frequency, decay amplitudes, both Q estimates, and the full resonance curve. For the absorber, record mass ratio, its own frequency, and residual amplitude versus the unabsorbed peak. Save one video of it working.

## Expected results

A lightly damped oscillator in air typically shows Q between 20 and 100, amplitude falling roughly 3–15% per cycle; a card vane can drop Q below 10. Resonance amplitude reaches roughly Q times the static deflection, so gentle driving builds large motion: for a 0.50 m pendulum, f0 ≈ 0.70 Hz, and 1 cm drive can build tens of centimetres of swing at high Q — start gently. The two Q estimates should agree within about 30%. A tuned absorber with mass ratio near 0.1 should cut main-mass amplitude at target frequency by at least a factor of 5, often to near invisibility.

## Troubleshooting

A flat, broad peak means damping too high or drive amplitude shrinking as you sweep faster; remove the vane and use the metronome. Amplitude growing without settling means exact resonance at high Q; reduce drive before something detaches. A useless absorber is mistuned; measure its frequency alone and adjust before reattaching. Seemingly reversed phase usually means comparing mass motion with hand effort instead of support motion.

## Harder variation

Map amplitude and phase together from video frames and fit the theoretical curves to extract Q and f0 jointly. Or build the absorber as a tunable pendulum and test how much mistuning, in percent, halves its effectiveness — the tolerance question every real installation faces.
