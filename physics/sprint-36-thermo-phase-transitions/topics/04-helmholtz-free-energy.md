# Topic 4 — Helmholtz Free Energy: Work Available at Fixed Temperature and Volume

A compressed gas in a cylinder can push a piston. A stretched rubber band can lift a weight. A charged capacitor can run a motor. In each case some stored energy is available as work and some is not, and temperature decides the split. The second-law sprint previewed the accounting device for this; now it gets its full treatment. The **Helmholtz free energy** F = U − TS answers a precise question: at constant temperature, how much work can a system deliver, at most, in going from one state to another? It is the first of the **thermodynamic potentials** — functions whose changes, under stated constraints, directly give work limits and equilibrium conditions. Master the pattern here and Gibbs energy in Topic 5 is a variation, not a new idea.

Start from the combined first and second laws for a reversible change: dU = T dS − p dV (+ μ dN if matter moves; Topic 6). This single equation, the **fundamental relation**, contains equilibrium thermodynamics in embryo. But U is naturally a function of S and V, and entropy is awkward to hold fixed in a laboratory. You control temperature with a bath and volume with a rigid vessel. The mathematical move that swaps a variable for its conjugate is a **Legendre transform**: define F = U − TS. Differentiate: dF = dU − T dS − S dT = (T dS − p dV) − T dS − S dT, so

dF = −S dT − p dV.

Now F is naturally a function of T and V, the variables you control, and its partial derivatives hand back the rest: S = −(∂F/∂T)_V and p = −(∂F/∂V)_T. Know F(T, V) for a system and you know everything equilibrium about it. That is what "potential" means here: one function, complete information, derivatives as extraction tools.

The work meaning comes from the second law. Let the system exchange heat with a reservoir at temperature T (constant) and do work W. Entropy generated overall cannot be negative: ΔS_system + ΔS_reservoir ≥ 0. The reservoir loses heat Q, so ΔS_reservoir = −Q/T. First law: ΔU = Q − W, so Q = ΔU + W. Substituting: ΔS − (ΔU + W)/T ≥ 0, hence W ≤ −(ΔU − TΔS) = −ΔF at constant T. So **the maximum work obtainable in an isothermal change is −ΔF**, achieved only reversibly; any irreversibility delivers less, the shortfall being T times entropy generated. If ΔF is positive, work must be supplied, at least ΔF. Note this W is total work, expansion included. At constant T and V specifically, no expansion work is possible, so the criterion sharpens: spontaneous change has ΔF < 0, equilibrium is the minimum of F at fixed T, V. A system in a rigid vessel in a thermostat settles where F is lowest; that is the equilibrium principle for those constraints, and Topic 8 generalises it.

Why "free"? Of the internal energy U, the part TS is bound: at temperature T, entropy S obliges the system to retain or dump heat in ways that cannot all become work. F is the part free to become work isothermally. The name is old (Helmholtz, 1882) but the bookkeeping is exact. A gas expanding isothermally keeps U constant (ideal gas) yet delivers work, paid for by heat absorbed; F falls because S rises. A rubber band stretched isothermally has nearly constant U too, but its entropy falls as chains align, so F rises and work must be supplied — and the band warms if stretched adiabatically, a parlour trick with real polymer physics inside.

Compute F for the ideal gas to see the machinery work. At constant T, ΔF = −∫p dV from V₁ to V₂ = −nRT ln(V₂/V₁). One mole at 300 K doubling volume: ΔF = −8.314 × 300 × ln 2 = −1729 J. Maximum work 1729 J, matching reversible isothermal work from earlier sprints. Free expansion into vacuum between the same states delivers zero work and wastes the whole 1729 J of potential; F, being a state function, fell by the same amount regardless. That contrast — state function change fixed, work delivered path-dependent, gap equal to destroyed potential — is the single most useful idea in applied thermodynamics. It prices irreversibility in joules.

F also governs phase equilibrium at fixed T, V, and it is the natural potential for systems where volume is clamped: sealed vessels, solids under fixed strain, and much of statistical mechanics, where F = −kT ln Z connects directly to the partition function Z. That last link is why F, less used in bench chemistry than G, is central in physics: compute Z from molecular energy levels and F follows, then p, S, U by differentiation. The statistical sprints ahead will cash this cheque.

A warning about reference states: absolute F values depend on conventions for U and S zeros. Only ΔF between states, at stated constraints, carries physical meaning for work and spontaneity. Tables therefore report formation free energies relative to elements in reference states. Quoting "the F of this sample" without a reference is incomplete; quoting ΔF for a specified change is a complete, testable claim.

> **Misconception:** "Free energy is energy the system has for free, extra energy from nowhere." No. F is a part of U, not an addition to it: F = U − TS ≤ U whenever T, S positive. It measures availability under isothermal conditions, and obtaining work equal to −ΔF requires heat exchange with a reservoir. Nothing is created; the second law's tax is itemised.

> **Misconception:** "If ΔF is negative the process will happen quickly, and if positive it cannot happen." ΔF gives direction and work limits under the stated constraints, not rates. Diamond to graphite has ΔF negative and takes geological time. Electrolysis has ΔF positive and runs happily with electrical work supplied. Kinetics and thermodynamics answer different questions; confusing them is the commonest error in this whole subject.

## Worked checks

**Check 1 — isothermal compression bill.** Compress 1 mol of ideal gas isothermally at 300 K from 24 L to 6 L (factor 4). ΔF = −nRT ln(V₂/V₁) = −2494 × ln(0.25) = +3458 J. Minimum work input 3458 J, reversible limit. A real compressor uses more; the excess leaves as extra heat to the surroundings. Magnitude check: RT at 300 K is about 2.5 kJ/mol, ln 4 = 1.386, product 3.46 kJ. Consistent.

**Check 2 — entropy from F.** Suppose a system's F(T, V) is known and at fixed V, F falls by 12 J when T rises 0.10 K near 300 K. Then S = −(∂F/∂T)_V ≈ 12/0.10 = 120 J/K. Sign check: F = U − TS falls with T if S positive, so slope negative, S positive. Any dataset giving F rising steeply with T at fixed V for an ordinary system should be suspected.

**Check 3 — pressure from F.** For 1 mol ideal gas at 300 K in 0.025 m³, p = −(∂F/∂V)_T. Since F contains −nRT ln V (plus T-only terms), ∂F/∂V = −nRT/V, so p = nRT/V = 2494/0.025 = 99,800 Pa, about 0.98 atm. The derivative route returns the equation of state, confirming F encodes it.

**Check 4 — wasted potential.** One mole of gas at 300 K free-expands from V to 3V in an insulated rigid container. ΔF (between end states at 300 K) = −RT ln 3 = −2740 J. Work delivered: zero. Entropy generated: ΔS = R ln 3 = 9.13 J/K, and T × S_gen = 300 × 9.13 = 2740 J. The destroyed work potential equals the free-energy drop, exactly. Two accountings, one number — the pattern from the second-law sprint, now with its general proof behind it.

## Calculation exercises

1. One mole of ideal gas expands isothermally at 350 K from 10 L to 40 L. Find ΔF and the maximum work. What work is delivered in free expansion between the same states, and what is the entropy generated?
2. A system at constant T = 300 K has ΔU = −5000 J and ΔS = −10 J/K in a change. Find ΔF and the maximum work obtainable. Interpret the sign of the entropy term.
3. Compressing 2 mol of ideal gas isothermally at 280 K to one-third of its volume: find ΔF and minimum work input. If the real compressor uses 6500 J, how much entropy is generated?
4. A rubber band stretched isothermally at 300 K has ΔU ≈ 0 and ΔS = −0.020 J/K. Find ΔF and the minimum work to stretch it. If stretched adiabatically and reversibly instead, does it warm or cool? Explain using entropy.
5. From dF = −S dT − p dV, state (∂F/∂T)_V and (∂F/∂V)_T. A material has F = a(T) − b ln V with b = 2500 J at the temperature of interest. Find its pressure at V = 0.020 m³ and identify what system this resembles.
6. A sealed rigid vessel (constant V) in a 300 K bath contains a reacting mixture. A proposed reaction step has ΔF = +2000 J at constant T, V. Can it proceed spontaneously? What if coupled to a second step with ΔF = −3500 J? State the principle.
7. Two moles of ideal gas at 320 K: find ΔF for isothermal expansion from 5 L to 5 L (no change) and from 5 L to 15 L. Why does ΔF depend only on the volume ratio, not the absolute volumes, for an ideal gas?
8. A heat engine operates isothermally in one step: a gas absorbs heat at 400 K expanding so ΔF = −4000 J, but delivers only 3000 J of work. How much entropy was generated in that step? What heat was absorbed (ideal gas, ΔU = 0)?

## Essay prompts

1. Derive W ≤ −ΔF at constant temperature from the first and second laws, stating every assumption. Where exactly does irreversibility enter as a shortfall?
2. "F is just U with a correction term; why invent a new quantity?" Answer using controlled variables, the Legendre transform idea, and the equilibrium-minimum principle at fixed T, V.
3. A free expansion and a reversible expansion share end states but deliver different work. Explain, using F as a state function and entropy generation, where the "missing" work went. Why is nothing actually missing?

## Solutions

1. ΔF = −nRT ln 4 = −8.314 × 350 × 1.386 = −4033 J. Maximum work 4033 J. Free expansion delivers 0; ΔS = nR ln 4 = 11.5 J/K, all generated, and TΔS = 4033 J of destroyed potential.
2. ΔF = ΔU − TΔS = −5000 − 300 × (−10) = −2000 J. Maximum work 2000 J. The entropy decrease binds 3000 J: ordering the system forces heat rejection that cannot become work.
3. ΔF = −nRT ln(1/3) = 2 × 8.314 × 280 × 1.099 = +5115 J. Minimum input 5115 J. Excess work 6500 − 5115 = 1385 J becomes extra heat; S_gen = 1385/280 = 4.95 J/K.
4. ΔF = 0 − 300 × (−0.020) = +6.0 J; minimum work 6.0 J. Adiabatic reversible stretch keeps total entropy constant; configurational entropy falls, so thermal entropy must rise — the band warms. (Testable against your lip, the classic demonstration.)
5. (∂F/∂T)_V = −S; (∂F/∂V)_T = −p. p = b/V = 2500/0.020 = 125,000 Pa. This is ideal-gas form with b = nRT; at 300 K, n ≈ 1.0 mol.
6. No: at constant T, V spontaneous change requires ΔF < 0. Coupled total ΔF = −1500 J < 0, so the pair can proceed, the favourable step paying for the unfavourable one — the principle behind ATP-coupled biochemistry and many industrial processes.
7. No change: ΔF = 0. Expansion by factor 3: ΔF = −2 × 8.314 × 320 × ln 3 = −5845 J. F contains −nRT ln V, so only ln(V₂/V₁) survives in differences.
8. Shortfall = 4000 − 3000 = 1000 J = T S_gen, so S_gen = 1000/400 = 2.5 J/K. Ideal gas ΔU = 0, so Q = W = 3000 J absorbed. (Reversibly it would have absorbed 4000 J and delivered 4000 J; irreversibility reduced both.)

## Summary

Helmholtz free energy F = U − TS is the thermodynamic potential for controlled T and V: dF = −S dT − p dV, with S and p as its derivatives. At constant T, maximum work is −ΔF; at constant T and V, equilibrium minimises F and spontaneous change lowers it. The gap between −ΔF and work actually delivered is T times entropy generated, pricing irreversibility exactly. You can now compute isothermal work limits, extract S and p from F, and judge spontaneity in rigid thermostatted systems. Forward: Topic 5 performs the same construction for constant pressure, giving Gibbs energy (node thermo-phase-transitions); statistical mechanics will compute F from the partition function (node stat-partition-functions).
