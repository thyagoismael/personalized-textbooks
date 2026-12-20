# Topic 6 — Doppler Effect

An ambulance siren sounds high as it approaches and drops as it passes, though the siren itself never changes. The pitch you hear is the rate at which wavefronts arrive at your ear, and motion — yours or the source's — changes that rate. For sound there is a medium, air, and that makes the two kinds of motion physically different, unlike light where only relative motion matters. Keeping them straight is the whole topic.

## Moving observer, stationary source

Wavefronts are spaced λ = v/f in the air. An observer moving toward the source at v_o meets them at closing speed v + v_o, so the received frequency is

$$f' = f (v + v_o)/v        (approaching)$$

Moving away, v_o changes sign: f' = f(v − v_o)/v. The wavelength in the air is unchanged; only the encounter rate changes. An observer fleeing at v_o = v never meets the next wavefront: f' = 0. Faster than sound, they outrun sound from behind entirely.

## Moving source, stationary observer

Now the wavelength itself changes. The source emits a wavefront, then moves toward you before emitting the next, so wavefronts ahead are squeezed to λ' = (v − v_s)/f, and

$$f' = f v/(v − v_s)        (source approaching)$$

Behind the source, λ' = (v + v_s)/f and f' = f v/(v + v_s). Combined, with signs chosen by approach positive:

$$f' = f (v ± v_o)/(v ∓ v_s)$$

Upper signs for approach. Memorise the structure, not the signs: observer motion modifies the numerator (encounter rate), source motion modifies the denominator (wavelength). The asymmetry is real and measurable: source approaching at 0.5v gives f' = 2f; observer approaching at 0.5v gives f' = 1.5f. Same relative speed, different pitch, because the air is a physical referee.

> **Misconception:** "Doppler shift depends only on relative speed, like a head-on collision." True for light (relativity removes the medium), false for sound. A wind also matters for sound: it carries the medium, changing effective v relative to the ground, and a steady wind shifts pitch for a stationary source and observer only if it changes during transit — in steady wind both wavefront spacing and travel speed change together and f' = f. Test any Doppler claim by asking: what is λ in the air, and how fast do fronts pass the ear? Those two questions never lie.

## Worked checks

**Worked check 1 — ambulance.** Siren f = 700 Hz, ambulance at 30 m/s (108 km/h), v = 343 m/s, you stationary. Approaching: f' = 700 × 343/(343 − 30) = 700 × 1.096 = 767 Hz. Receding: f' = 700 × 343/373 = 644 Hz. The drop across the pass is from 767 to 644 Hz, ratio 0.84 — clearly audible, about three semitones. Note the asymmetry: +67 Hz approaching, −56 Hz receding. Equal speeds, unequal shifts, the denominator at work.

**Worked check 2 — you move.** Same siren stationary, you drive toward it at 30 m/s: f' = 700 × (343 + 30)/343 = 761 Hz. Slightly less than the moving-source 767 Hz. The difference is second order in v_s/v, small at road speeds, decisive at high Mach.

**Worked check 3 — reflection (radar/sonar principle).** A bat emits 50 kHz, flies at 8 m/s toward a stationary wall. The wall receives f_wall = 50,000 × 343/(343 − 8) = 51,200 Hz, reflects it as a stationary source at that frequency, and the bat, moving observer, hears f' = 51,200 × (343 + 8)/343 = 52,400 Hz. Double shift, about +4.8%. Police radar and medical ultrasound Doppler do the same with electromagnetic waves and blood cells; the factor of two from reflection is the signature. Bats compensate by lowering their emitted frequency as they speed up, keeping the echo in their ear's most sensitive band — Doppler shift compensation, measured behaviour, not speculation.

As v_s approaches v, the denominator v − v_s approaches zero: wavefronts pile up at the source, forming a shock wave. Beyond Mach 1, the source outruns its sound, trailing a Mach cone with half-angle sin θ = v/v_s = 1/Mach. The sonic boom is the cone sweeping past you — not a sound the plane makes at the moment it "breaks the barrier", but a continuous shock surface dragged along the whole supersonic path. A whip crack and a bullet's snap are small sonic booms from tips and projectiles moving supersonically.

Everyday uses: a train horn's drop tells its speed; a passing car's tyre noise pitch estimates velocity; ultrasound measures blood flow; weather radar measures wind by Doppler shift of rain echoes. In each case the formula is inverted: measure f', solve for v_s or v_o.

## Angles, wind, and measuring with shifts

Only the radial component of motion — toward or away along the line joining source and listener — shifts frequency. A source passing at closest approach has, at that instant, zero radial velocity and no shift, however fast it moves across your field of view; the pitch drop of a passing vehicle is steepest near the pass point precisely because radial velocity swings from near +v_s to near −v_s there. For a source moving at angle θ to the line of sight, replace v_s with v_s cos θ. Wind complicates the bookkeeping but not the principle: sound speed relative to the ground becomes v plus the wind component along propagation, wavefront spacing adjusts accordingly, and a steady wind alone produces no shift between stationary source and listener — it changes travel time and, through wind gradients, refracts sound upward or downward, which is why distant sounds carry farther downwind. Temperature gradients do the same refraction, bending sound toward cooler air and creating night-time audibility. When inverting a measured shift into a speed, the error budget is dominated by angle and by v (temperature) uncertainty, not by frequency measurement, which electronics does superbly. State the geometry before trusting the number.

## Exercises — calculation

1. A horn emits 400 Hz. Source approaches a stationary listener at 25 m/s (v = 343). f' approaching and receding?
2. Listener moves toward a stationary 400 Hz source at 25 m/s, then away at 25 m/s. f' in each case? Compare with Exercise 1.
3. Source and listener approach each other, each at 20 m/s, f = 500 Hz. f'? Then both recede at 20 m/s.
4. A train horn is heard at 440 Hz approaching and 380 Hz receding. Find the train's speed and the horn's true frequency (v = 343).
5. A bat flies at 6 m/s toward an insect also flying toward the bat at 2 m/s. Emitted 60 kHz. Frequency at the insect, and echo frequency back at the bat (two-step reflection, insect as moving reflector — approximate it as receiving then re-emitting at the received frequency, moving toward bat).
6. A jet at Mach 2.0: Mach cone half-angle? If it flies level at 10 km altitude, roughly how far behind the point overhead is the plane when its boom reaches you? (Geometry estimate; state assumptions.)
7. Ultrasound blood-flow: emitted 5.0 MHz in tissue (v = 1540 m/s), reflected from blood moving toward the probe at 0.50 m/s. Doppler shift of the echo (double-shift formula, small-speed approximation f' ≈ f(1 + 2u/v))?
8. A car passes; its engine note drops by a factor 0.90 from approach to recession. Estimate its speed (v = 343).

## Solutions

1. Approaching: 400 × 343/318 = 431 Hz. Receding: 400 × 343/368 = 373 Hz.
2. Toward: 400 × 368/343 = 429 Hz. Away: 400 × 318/343 = 371 Hz. Slightly smaller shifts than moving source (431/373): the asymmetry.
3. Approaching: f' = 500 × (343 + 20)/(343 − 20) = 500 × 363/323 = 562 Hz. Receding: 500 × 323/363 = 445 Hz.
4. Let β = v_s/v. f_app = f/(1 − β) = 440; f_rec = f/(1 + β) = 380. Ratio 440/380 = (1 + β)/(1 − β) = 1.158 → β = 0.0732, v_s = 25.1 m/s (90 km/h). f = 440 × (1 − 0.0732) = 408 Hz.
5. At insect: source approaching, observer approaching: f = 60,000 × (343 + 2)/(343 − 6) = 60,000 × 345/337 = 61,400 Hz. Echo: insect as source approaching at 2, bat observer approaching at 6: f' = 61,400 × (343 + 6)/(343 − 2) = 61,400 × 349/341 = 62,800 Hz. Total shift +4.7%.
6. sin θ = 1/2, θ = 30°. Boom reaches ground along a cone; crude estimate: sound from overhead point takes 10,000/343 ≈ 29 s, in which the plane (686 m/s) travels about 20 km. Order of magnitude: the plane is far past when you hear the boom. (Exact geometry gives a similar tens-of-km figure.)
7. Δf ≈ f × 2u/v = 5.0 × 10⁶ × 1.0/1540 ≈ 3250 Hz. An audible-frequency shift extracted from a megahertz carrier — that is why Doppler ultrasound can be listened to.
8. Ratio f_rec/f_app = (v − v_s)/(v + v_s) = 0.90 → v_s/v = 0.10/1.90 = 0.0526, v_s ≈ 18 m/s = 65 km/h.

## Exercises — essay

1. Explain to a shopkeeper why the ambulance siren drops in pitch as it passes even though the driver does nothing, and why the drop is sudden rather than gradual.
2. "Only relative motion can matter; the air cannot know who is moving." Refute with the 0.5v example and the wavelength-versus-encounter-rate distinction. Why does light behave differently (one sentence)?
3. A sonic boom is heard by everyone along a supersonic flight path, not just where the plane "breaks the sound barrier." Explain with the Mach cone, and why no boom is heard ahead of the plane.

## Summary

f' = f(v ± v_o)/(v ∓ v_s). Observer motion changes encounter rate (numerator); source motion changes wavelength in the air (denominator). Reflection doubles the shift. At Mach 1 wavefronts pile into a shock; beyond it, a Mach cone with sin θ = 1/Mach trails the source.

**What you can now do:** compute shifts for any combination of motions, invert a measured shift into a speed, handle echo (double) shifts, and estimate Mach-cone geometry.

**Forward:** Topic 7 assembles pipes, strings, and harmonics into musical instruments and timbre — why the same pitch sounds different, and what a spectrum tells you.
