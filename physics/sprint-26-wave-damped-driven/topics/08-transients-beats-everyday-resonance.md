# 8. Transients, Beats, and Resonance in Everyday Systems

Start a washing machine's spin cycle and the whole machine shakes violently for a few seconds, then settles into a smooth hum as speed rises. Start a motor on a flexible mount and vibration peaks, then fades. Two guitar strings tuned almost alike produce a slow pulsing loudness. A child pumping a swing builds amplitude over many cycles, not instantly. These are the time-domain faces of this sprint: transients that decay, beats between close frequencies, and resonant build-up that takes time. Steady-state formulas tell you where a system ends; this topic tells you how it gets there, and surveys where resonance helps and harms in daily life.

## Transients: the part that dies

The full solution is steady state plus transient:

$$x(t) = A cos(ω t - φ) + (transient) e^(-γ t) cos(ω_d t - φ_t)$$

The transient is the free oscillation of Topics 2–3, present because initial conditions rarely match the steady state. It rings at ω_d, decays with τ = 1/γ, and after about 4τ only the driven term remains. Two practical consequences. First, measurements taken too soon after switching on a drive mix both terms; wait several τ before trusting amplitude readings, especially for high Q where τ is long. Second, during start-up of rotating machinery the drive frequency sweeps upward through resonance: response depends on sweep rate versus τ. Sweep fast and amplitude never builds; dwell at resonance and it reaches the full Q amplification. The washing machine shakes hardest as spin speed passes the suspension resonance, then smooths out above it — it lives, in normal operation, in the isolation region r > √2, crossing the dangerous band quickly. Variable-speed drives are programmed to avoid dwelling at known resonant speeds for exactly this reason.

Resonant build-up itself is a transient: driven exactly at ω₀ from rest, amplitude grows approximately as A_res(1 − e^(−γ t)). Half of final amplitude takes τ ln 2; 95% takes 3τ. For the recurring system τ = 2.5 s, so full 0.25 m amplitude needs about 7.5 s of perfectly timed driving, roughly 24 cycles. For a building mode with τ = 32 s (Topic 7), an earthquake must shake near the modal frequency for tens of seconds to build full response; brief shaking is partly forgiven. Duration is a safety factor, quantifiable through γ.

## Beats

Add two oscillations of close frequencies f₁ and f₂, similar amplitudes:

cos(2πf₁t) + cos(2πf₂t) = 2 cos(2π f_avg t) cos(π Δf t), where Δf = f₁ − f₂.

The ear hears a tone at the average frequency whose loudness pulses at the **beat frequency** |Δf|: strings at 440 and 442 Hz beat twice per second. Musicians tune by beats, adjusting until pulsing slows to zero. Beats also appear when a transient at ω_d interferes with steady drive near ω₀: amplitude pulses at |f − f_d| while the transient decays. Two motors at slightly different speeds produce beat vibration that comes and goes, fooling inspectors who sample briefly. In electronics, extracting the difference frequency is heterodyne detection, the basis of radio receivers: beats, industrialised.

## Self-excited oscillation: when the system drives itself

Some systems sustain oscillation at their own natural frequency with no periodic external force, drawing energy from a steady source through a feedback mechanism: a violin string under a steadily moving bow (stick–slip friction), a flag flapping in steady wind (vortex shedding), a clarinet reed, brake squeal, and — dangerously — aircraft flutter and galloping of ice-coated power lines. The energy source is steady; the oscillation itself modulates how energy is extracted, with phase such that net work per cycle is positive until nonlinearity limits amplitude. This is not resonance with an external periodic force, though it lives at the natural frequency and is often confused with it. The distinction matters for fixes: detuning from a drive frequency helps against forced resonance, but self-excitation demands removing the feedback mechanism or adding damping until net work per cycle is negative. The famous Tacoma Narrows Bridge collapse of 1940 is now understood primarily as aeroelastic self-excitation (torsional flutter), not simple resonance with vortex shedding at a fixed frequency — a correction worth knowing, because the popular story teaches the wrong fix.

## Everyday resonance survey

**Vehicles:** wheel imbalance drives at rotation frequency; suspension and body modes near 1 Hz, wheel-hop mode near 10–12 Hz. A tyre imbalance felt at one road speed and not others is resonance crossing. Engine mounts isolate firing-frequency vibration at cruise but must survive start-up crossing.

**Buildings and bridges:** wind vortex shedding, pedestrian synchronisation (the London Millennium Bridge swayed in 2000 as walkers unconsciously matched the deck's lateral motion, a feedback loop; dampers fixed it), tuned mass dampers — a large mass on springs with its own damping, tuned to the building mode, absorbing energy: Taipei 101 carries a 660-tonne pendulum damper. The damper is this sprint's oscillator coupled to the building's, trading amplitude for controlled dissipation.

**Acoustics and music:** instrument bodies, room modes reinforcing bass notes that fit the room, mufflers using Helmholtz resonators to cancel specific frequencies, and hearing itself: the cochlea is a bank of resonators, each region tuned to a frequency.

**Electrical:** radio tuning, crystal oscillators, MRI, induction heating; unwanted, power-grid oscillations and filter ringing.

**Human body:** whole-body vibration sensitivity peaks near 4–8 Hz, setting seat and machinery exposure standards.

**Nature:** the Bay of Fundy's extreme tides come from basin resonance near the lunar driving period; seiches slosh in lakes and harbours at natural periods after storms.

> **Misconception:** "Every large oscillation is resonance, and every resonance is dangerous." Large oscillation can be self-excited, transient, or simply strongly driven off-resonance. And resonance is a tool as often as a hazard: without it, no radio selectivity, no crystal clocks, no musical instruments, no MRI. The engineering skill is not fearing resonance but accounting for it: frequencies, Q, drive spectrum, build-up time, allowable amplitude.

## Worked example: will it build up in time?

A footbridge mode: f₀ = 2.0 Hz, ζ = 0.005 (Q = 100), so γ = ζ ω₀ = 0.005 × 12.57 ≈ 0.0628 s⁻¹, τ ≈ 15.9 s. A group marching in step at 2.0 Hz for 20 s drives it. Build-up factor 1 − e^(−γ t) = 1 − e^(−1.26) ≈ 0.72 of full resonant amplitude. Full amplification would be Q = 100 times static; they reach about 72 times. If static deflection under the harmonic force component is 0.1 mm, amplitude reaches about 7.2 mm, acceleration ω²A ≈ 158 × 0.0072 ≈ 1.14 m/s² — alarming to pedestrians, who then break step, removing the drive: human feedback as accidental damper. Designers add real dampers to raise ζ to 0.02 or more, cutting Q to 25 and τ to 4 s. Numbers like these, not slogans, decide whether a bridge gets dampers.

Check the beat side: if the group marches at 1.9 Hz instead, response is off-resonance steady state plus transient at 2.0 Hz, beating at 0.1 Hz with period 10 s while transient decays over τ ≈ 16 s. Observers would report surging every ten seconds. Recognising beats in a report points straight at two close frequencies.

## Exercises

1. Recurring system driven at resonance from rest: amplitude after 1.0 s, 2.5 s, 7.5 s, as fraction of final 0.25 m.
2. Two tuning forks, 512 and 515 Hz, sound together. Beat frequency? If wax on one fork lowers it to 513 Hz, new beat rate?
3. A motor mount resonance f₀ = 12 Hz, ζ = 0.04. Motor sweeps 0 to 30 Hz in 3 s. Estimate τ and comment on whether full resonant amplification (Q = ?) develops during crossing.
4. A system Q = 50 at f₀ = 60 Hz is driven at resonance for only 0.10 s. Fraction of steady amplitude reached?
5. Transient plus steady state: drive at 19 Hz, system f_d = 20 Hz, γ = 0.5 s⁻¹. Beat period in the early response? How long until transient is under 5%?
6. Taipei 101's damper mass is 660 tonnes. If building modal mass is roughly 100,000 tonnes, mass ratio is about 0.66%. Why can such a small ratio control the mode? Answer in terms of tuning and dissipation, qualitatively.
7. A washing machine suspension f₀ = 3.0 Hz, spin reaches 20 Hz. Compute r at full spin and estimate transmissibility (undamped approx). Why is the violent phase brief?
8. Distinguish forced resonance, self-excited oscillation, and beats in one sentence each, with an example.

## Solutions

1. Fraction 1 − e^(−0.40 t). t = 1.0: 0.33, amplitude ≈ 0.082 m. t = 2.5: 0.63, ≈ 0.158 m. t = 7.5: 0.95, ≈ 0.238 m. Build-up is gradual; instant full amplitude never happens.
2. Beat 3 Hz. Waxed: |515 − 513| = 2 Hz. Tuning by slowing beats toward zero.
3. γ = ζ ω₀ = 0.04 × 75.4 ≈ 3.0 s⁻¹, τ ≈ 0.33 s. Q = 1/(2ζ) = 12.5. Sweep passes the bandwidth Δf = f₀/Q ≈ 0.96 Hz in about 0.96/10 ≈ 0.10 s (sweep rate 10 Hz/s), shorter than τ, so amplitude builds only partially, roughly a third of full. Fast crossing is protective; dwelling would not be.
4. τ = Q/(π f₀) = 50/188 ≈ 0.265 s. Fraction 1 − e^(−0.10/0.265) = 1 − e^(−0.377) ≈ 0.31. Short drives do not reach steady state; pulse duration versus τ decides.
5. Beat frequency |20 − 19| = 1 Hz, period 1.0 s. Transient under 5% after 3τ = 3/0.5 = 6.0 s. Early surging at 1 Hz, settling by about 6 s.
6. The damper is tuned to the building mode, so it resonates: its relative motion is amplified, and its own damping dissipates energy drawn from the building each cycle. Small mass, large relative amplitude, continuous dissipation — it acts as an energy sink at exactly the problem frequency, splitting the original mode into two less responsive ones. Mass ratio sets how much frequency split and damping can be achieved; under 1% already helps greatly.
7. r = 20/3 ≈ 6.7. Transmissibility ≈ 1/(r² − 1) ≈ 0.023: strong isolation at full spin. Violence occurs crossing r = 1 during acceleration, brief if the drive accelerates briskly and does not dwell; unbalanced laundry makes the drive force large exactly during that crossing.
8. Forced resonance: periodic external force near ω₀ builds large response at drive frequency (radio tuner, marching on bridge). Self-excited: steady energy source plus feedback sustains oscillation at natural frequency (violin string, flutter). Beats: interference of two close frequencies pulses at their difference (tuning forks at 440 and 442 Hz).

## Essay prompts

1. The Tacoma Narrows story is usually told as simple resonance. Explain what self-excitation changes about the diagnosis and the fix, and why the distinction matters beyond bridges.
2. Design a vibration strategy for a washing machine: mount stiffness, damping, spin profile, unbalanced load detection. Use r, √2, Q, τ, and build-up in your argument.
3. Pick one everyday system (vehicle, building, instrument, radio, body) and give a full resonance account: natural frequency, Q or ζ, drive frequencies, build-up time, failure or function, and the design response.

## Summary

Full response is steady state plus a transient ringing at ω_d and decaying over τ = 1/γ; resonant amplitude builds as 1 − e^(−γ t), so duration and sweep rate decide how much of the Q amplification is ever reached. Close frequencies beat at their difference. Self-excited oscillation, fed by steady energy through feedback, must be distinguished from forced resonance. Across vehicles, buildings, acoustics, electronics, and nature, the same account — ω₀, ζ or Q, drive spectrum, build-up, allowable amplitude — decides help versus harm.

What you can now do: predict build-up and settling times, recognise and use beats, classify large oscillations correctly, and audit an everyday system for resonance risk or opportunity.

Forward link: next nodes treat waves in strings, air, and solids (wave-* series), where oscillators couple into travelling disturbances and resonance becomes standing-wave modes; the driven damped oscillator remains the local model for every mode.
