# Evaluation — PV-024 Power Quality and Mini-Grids

Sprint UUID: 387b2796-254f-47de-846a-2628a6385413

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the UUID exactly when submitting. There are no solutions in this document. Roughly ninety minutes, without notes first; a calculator is expected. Generic Brazilian values (220 V, 60 Hz) apply unless a question states otherwise.

## Calculation questions

1. A house exports 5.0 kW through feeder impedance R = 0.35 Ω, X = 0.12 Ω at 220 V, unity power factor. Find the voltage rise in volts and percent. How much reactive absorption would cancel the rise, and is that plausible for a 5 kVA inverter already delivering 5.0 kW?
2. An inverter rated 8 kVA must absorb Q = 3.0 kvar for voltage support. Find the maximum active power it can simultaneously deliver. If instead it delivers P = 7.0 kW, find the maximum |Q|.
3. A load draws P = 24 kW at power factor 0.82 lagging. Find Q and S, and the capacitor rating to correct to power factor 0.97. State one check required before installing the bank.
4. A mini-grid genset has S_base = 160 kVA and H = 3.0 s. A 20 kW load step is applied. Find the initial rate of change of frequency and the approximate frequency 0.5 s later if no control responds.
5. Two diesel units, 45 kW and 90 kW, both at 4 percent droop, share a load increase of 27 kW from a 60.00 Hz setpoint. Find each unit's sensitivity in kW/Hz, the settling frequency before secondary control, and each unit's share.
6. Grid-forming units A (6 kW, m_p = 0.09 Hz/kW) and B (18 kW, m_p = 0.03 Hz/kW) share a 16 kW load with common f_0 = 60.3 Hz. Find the operating frequency and each output, and check loading percentages.
7. A current has I₁ = 16 A, I₃ = 6.4 A, I₅ = 3.2 A, I₇ = 1.6 A, I₉ = 0.8 A. Find THD_I and RMS current. If this is the per-phase current of a balanced three-phase load, find the neutral RMS current.
8. A bus has short-circuit capacity 750 kVA. Capacitor banks of 30 kvar and 75 kvar are proposed. Find the parallel-resonance harmonic order for each and assess the risk with a load emitting strong 5th and 7th harmonics.
9. A load draws I₅ = 12 A and I₇ = 7 A through source reactance X₁ = 0.04 Ω at 220 V. Estimate V₅, V₇, and voltage THD from these components. Repeat the THD estimate if the source is twice as stiff.
10. A fault of 6000 A must be cleared without damaging a copper PVC cable (k = 115). Find the minimum cross-section if clearing takes 0.10 s, and if a current-limiting device clears in 0.02 s. A 220 V circuit with loop impedance 0.70 Ω: find fault current and whether a 25 A breaker with 5–10× magnetic band trips instantly with certainty.
11. An island load is 70 kW. PV producing 38 kW falls to 10 kW in a cloud edge; the battery must carry the deficit for 12 minutes until a diesel loads. Find required battery power headroom and deliverable energy. If usable battery energy is 60 kWh, what fraction must be held in reserve during PV hours?
12. A hybrid mini-grid has noon load 22 kW, a 45 kW diesel with 30 percent minimum loading, PV available 40 kW, and battery charge capability 12 kW. Find usable PV and curtailment with the diesel running, and with the diesel off. PV genuinely displacing diesel generation is 90 kWh/day at marginal 0.31 L/kWh and delivered diesel costs R$6.80/L: find the annual fuel saving in reais.

## Essay questions

1. Voltage is local and frequency is global. Develop this statement into a comparison of voltage and frequency control: what each variable measures, which devices control it, on what timescales, and why reactive power is a strong lever in some networks and a weak one in others. Include numbers.
2. A building suffers overheated neutrals, a hot transformer, and blown capacitor fuses, while phase currents are balanced and within rating. Construct a single harmonic-based explanation covering all three symptoms, with the relevant arithmetic, and propose a mitigation sequence.
3. Protection designed for a stiff utility source can be blind in an inverter-fed island. Explain the fault-current mechanism, then design a protection and coordination scheme for a battery-inverter mini-grid, including personnel protection and commissioning tests.
4. A diesel/PV hybrid's fuel savings saturate as the array grows. Explain the minimum-load wall, instantaneous versus annual penetration, and how storage, diesel-off operation, and energy-management policy change the economics. Use numbers throughout.

## Self-report

Rate your confidence 1–5 in each area: voltage control and reactive power; frequency control and droop; parallel grid-forming inverters; harmonics and THD; harmonic effects and mitigation; protection coordination; mini-grid stability; diesel/PV hybrids. Name one idea from this sprint you would re-teach differently, and one calculation you found hardest and why.
