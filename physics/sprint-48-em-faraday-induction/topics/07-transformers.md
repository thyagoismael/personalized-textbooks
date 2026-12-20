# 7. Transformers: Trading Voltage for Current

A hydroelectric plant generates at perhaps 13.8 kV, transmits across hundreds of kilometres at 500 kV or more, and your house receives 127 or 220 V. The device that changes voltage level, with no moving parts and efficiency above 99% in large units, is the transformer: two coils sharing a magnetic core. It works only on AC — changing flux is the whole mechanism — and that single fact decided the war of currents in favour of AC grids. This topic derives the ideal transformer, then previews real losses.

## 7.1 Ideal transformer derivation

Primary coil N₁ turns and secondary N₂ turns wound on a common iron core. Assume all flux Φ(t) in the core threads both coils (perfect coupling, no leakage), core permeability huge so magnetising current negligible, winding resistance zero. Faraday applied to each coil:

$$ ε₁ = −N₁ dΦ/dt,   ε₂ = −N₂ dΦ/dt $$

Divide: ε₂/ε₁ = N₂/N₁. With ideal windings, terminal voltages equal EMFs:

$$ V₂/V₁ = N₂/N₁ $$

Step up with more secondary turns, step down with fewer. Energy conservation for ideal (lossless) transformer: power in = power out, V₁I₁ = V₂I₂ (rms, in phase for resistive load), so

$$ I₂/I₁ = N₁/N₂ = V₁/V₂ $$

Voltage up, current down, product fixed. A transformer trades voltage for current; it does not create power. Impedance transforms as square of turns ratio: load R on secondary looks like R(N₁/N₂)² from primary — impedance matching for audio, radio, and power electronics.

**Worked check.** Primary 220 V rms, N₁ = 1100, N₂ = 60. V₂ = 220 × 60/1100 = 12 V rms. Load draws 2.0 A secondary (24 W). Primary current ideal = 24/220 = 0.11 A. Check ratio: I₂/I₁ = 18, N₁/N₂ = 18.3, rounding. Small primary current, larger secondary current, same power.

## 7.2 Why transmit at high voltage

Line loss is I²R_line. Deliver power P at voltage V: I = P/V, loss = P²R_line/V². Raise V by factor 10, loss falls by factor 100. Hence generation stepped up to hundreds of kV for transmission, stepped down in stages near loads. Numbers: deliver 100 MW over line resistance 10 Ω. At 10 kV, I = 10,000 A, loss = 10⁸ × 10 = 1000 MW — absurd, more than delivered. At 500 kV, I = 200 A, loss = 200² × 10 = 0.40 MW, 0.4%. That calculation built the modern grid. Insulation, corona discharge, and safety cap transmission voltage; economics picks the level.

DC transmission (HVDC) competes for very long or undersea links because it avoids reactive losses, but conversion stations cost heavily; transformers remain the cheap, robust default for AC networks. Note a transformer cannot change DC voltage in steady state: constant primary current gives constant flux, zero secondary EMF, and primary current limited only by winding resistance — connecting a transformer to DC battery can burn it. Switch-mode power supplies chop DC into high-frequency AC, transform, rectify back — small transformers because high frequency means large dΦ/dt with small core.

## 7.3 Magnetising current and core behaviour

Real primary draws magnetising current even with secondary open, to establish core flux; it is largely reactive (90 degrees phase), consuming little average power but loading lines. Core flux amplitude is set by applied voltage: V₁ ≈ N₁A_core ω B_max/√2 (rms form), so B_max ∝ V₁/(f N₁ A). Apply overvoltage or underfrequency and core saturates: inductance collapses, current spikes, heating and distortion follow. This V/f limit governs transformer and motor operation; variable-frequency drives keep V/f constant.

When secondary load current flows, its flux opposes primary flux (Lenz); primary draws additional current to restore core flux to the value voltage demands. The core flux stays nearly constant regardless of load — a beautiful self-regulation: load ampere-turns N₂I₂ are balanced by extra primary ampere-turns N₁ΔI₁. That balance is the microscopic reason I₁ scales inversely with turns ratio.

## 7.4 Losses preview

Real transformers lose energy four ways. (1) **Copper loss**: I²R in windings, grows with load squared. (2) **Eddy current loss** in core: changing flux drives circulating currents in iron; lamination into thin insulated sheets cuts it (topic 3). (3) **Hysteresis loss**: magnetising iron back and forth each cycle dissipates energy proportional to loop area in B-H curve, times frequency and volume. (4) **Leakage flux**: some flux misses secondary, acting like series inductance, causing voltage droop under load. Large power transformers reach 99.5% efficiency; small wall adapters, 70–90%. Losses become heat; oil cooling and radiators on pole transformers exist for this reason. Efficiency peaks where copper loss equals core loss, a standard design point.

> **Misconception:** "A step-up transformer increases power, since voltage is higher." Power out cannot exceed power in; current falls in inverse ratio. Anyone selling a device that multiplies both voltage and current passively is selling a perpetual motion machine. Check P = VI on both sides, always.

## 7.5 Autotransformers and isolation

An autotransformer uses one tapped winding: cheaper, smaller, but no electrical isolation between primary and secondary. Isolation transformers separate circuits for safety — medical equipment, workbenches — breaking ground paths so touching one conductor does not complete a circuit through earth. Turns ratio 1:1, purpose purely isolation. Instrument transformers scale large currents and voltages down for metering and protection relays, isolating instruments from lethal levels.

## 7.6 Reading a nameplate

A distribution transformer nameplate states kVA rating, primary and secondary voltages, frequency, impedance percent, and cooling class. kVA, not kW, because heating follows current regardless of load power factor. Impedance percent tells voltage droop and short-circuit current: a 5% impedance unit delivers about 20 times rated current into a short circuit, which protection must interrupt. Frequency rating matters through V/f and core loss: a 60 Hz unit on 50 Hz at same voltage runs higher flux density and may overheat. Reading the plate with this topic's physics — turns ratio from voltages, current from kVA, flux from V/f, losses from efficiency — turns a metal box on a pole into a specified, predictable component.

## Exercises

### Calculation

1. N₁ = 2000, N₂ = 100, V₁ = 220 V rms. V₂? Load 44 W resistive: I₂, I₁ ideal?
2. Step-up: 13.8 kV to 500 kV. Turns ratio N₂/N₁? If secondary current 200 A, primary current ideal? Power?
3. Deliver 10 MW, line R = 5.0 Ω. Loss at 20 kV and at 200 kV. Percentages?
4. Transformer 220 V to 12 V, secondary load R = 6.0 Ω. Reflected resistance at primary? Primary current?
5. Core: V₁ = 220 V rms, f = 60 Hz, N₁ = 550, A_core = 0.0020 m². Estimate B_max using V_rms = N A ω B_max/√2. If f drops to 50 Hz at same V, new B_max? Risk?
6. Efficiency 98%, output 9.8 kW. Input power? Loss as heat?
7. Phone charger switch-mode at 100 kHz versus 60 Hz transformer, same voltage and B_max and turns: core area ratio needed (from V ∝ f N A B)? Why are chargers small?
8. Primary 127 V, N₁ = 635. Need 24 V secondary: N₂? Load 1.0 A secondary: primary current ideal, power?

### Solutions

1. V₂ = 220 × 100/2000 = 11 V. I₂ = 44/11 = 4.0 A. I₁ = 44/220 = 0.20 A.
2. Ratio = 500/13.8 = 36.2. I₁ = 200 × 36.2 = 7240 A (generator-side busbars carry kiloamperes). P = 500 kV × 200 A = 100 MW; check primary 13.8 kV × 7240 A = 100 MW.
3. At 20 kV: I = 500 A, loss = 500² × 5 = 1.25 MW, 12.5%. At 200 kV: I = 50 A, loss = 12.5 kW, 0.125%. Factor 100 from factor 10 voltage.
4. Turns ratio N₁/N₂ = 220/12 = 18.3. Reflected R = 6.0 × 18.3² = 2017 Ω. I₁ = 220/2017 = 0.109 A. Check power: V₂²/R = 144/6 = 24 W; V₁I₁ = 24 W.
5. ω = 377. B_max = V√2/(N A ω) = 311/(550 × 0.0020 × 377) = 311/415 = 0.75 T. At 50 Hz B_max scales 60/50: 0.90 T. Higher, toward saturation (iron saturates 1.5–2 T); margin shrinks, magnetising current rises nonlinearly.
6. Input = 9.8/0.98 = 10.0 kW. Loss = 0.20 kW = 200 W heat.
7. A ∝ 1/f for fixed V, N, B: ratio 60/100000 = 6 × 10⁻⁴. In practice turns also reduce; high frequency permits tiny ferrite cores. That is why modern chargers shrank.
8. N₂ = 635 × 24/127 = 120 turns. Power = 24 W. I₁ = 24/127 = 0.19 A.

### Essay prompts

1. Explain, with the I²R calculation, why AC won the war of currents, and what modern power electronics changed about that verdict (HVDC, switch-mode supplies).
2. Core flux in a loaded transformer stays almost constant. Explain the ampere-turn balance mechanism and how Lenz's law enforces it.
3. A transformer hums, runs warm with no load, and burns if connected to DC. Explain all three from flux, losses, and saturation.

## Summary

Ideal transformer: V₂/V₁ = N₂/N₁, I₂/I₁ = N₁/N₂, power conserved, impedance scales as turns squared. High-voltage transmission cuts I²R loss as 1/V². Core flux set by V/f; saturation, copper, eddy, hysteresis, leakage losses limit real units. DC does not transform.

**What you can now do:** apply turns ratios both ways, audit power, compute transmission loss, estimate core flux density and V/f risk.

**Forward:** topic 8, inductance, is the single-coil version of flux linkage; AC circuits later treat transformer reactance properly.
