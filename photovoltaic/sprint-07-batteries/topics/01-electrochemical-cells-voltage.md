# Topic 1 — Electrochemical Cells and Cell Voltage

A battery is a chemical reactor whose reaction is split in two. Oxidation at one electrode releases electrons; reduction at the other consumes them; the external circuit is the only path electrons can take between the two, so the reaction rate is set by the current drawn. Ions move through the electrolyte inside the cell to complete the circuit and keep charge neutrality. Everything else in this sprint — capacity, charging, ageing — is bookkeeping and kinetics built on that split reaction.

## Half-reactions and the galvanic cell

Consider a generic discharge. At the negative electrode (the anode during discharge), a material is oxidised, for example Zn → Zn^{2+} + 2e^{-}. At the positive electrode (the cathode during discharge), a material is reduced, for example Cu^{2+} + 2e^{-} → Cu. The labels anode and cathode swap between charge and discharge because the reaction direction reverses; battery practice therefore usually says positive and negative electrode, which never swap. The electrolyte conducts ions but not electrons; if it conducted electrons, the cell would short itself internally and deliver its energy as heat.

The driving force is the Gibbs free energy change ΔG of the overall reaction. For a reaction transferring n electrons per formula unit at cell voltage E,

$$ ΔG = −nFE $$

where F = 96 485 C/mol is the Faraday constant, the charge of one mole of electrons. A spontaneous discharge has ΔG < 0 and E > 0. This equation is the bridge between chemistry and circuit theory: a reaction with ΔG = −193 kJ/mol and n = 2 gives E = 193 000/(2 × 96 485) ≈ 1.00 V. Voltage is energy per unit charge, so a high-voltage chemistry is simply a reaction that releases more free energy per electron transferred.

Each half-reaction has a standard electrode potential measured against the standard hydrogen electrode. The cell voltage is the difference: E_{cell} = E_{cathode} − E_{anode}, using reduction potentials for both. Zinc (−0.76 V) against copper (+0.34 V) gives 1.10 V, the Daniell cell. Lead dioxide against lead in sulfuric acid gives about 2.05 V per cell, which is why a nominal 12 V lead-acid battery contains six cells in series. A lithium iron phosphate (LFP) cell gives about 3.2 V, so four in series make a nominal 12.8 V battery. Series connection adds voltages; it does not add ampere-hour capacity, a point quantified in Topic 8.

## Why voltage depends on state of charge

Electrode potentials are not constants. The Nernst equation gives the dependence on the activities (effective concentrations) of reactants and products:

$$ E = E° − (RT/nF) ln Q $$

where R = 8.314 J/(mol·K), T is absolute temperature, and Q is the reaction quotient. At 25 °C, RT/F ≈ 25.7 mV, and (RT/F) ln 10 ≈ 59 mV, so each tenfold change in Q shifts a one-electron potential by about 59 mV. As a cell discharges, reactants are consumed and products accumulate, Q grows, and E falls. The shape of that fall — steep, sloping, or flat — is a fingerprint of the chemistry. In lead-acid cells the electrolyte itself is a reactant: sulfuric acid is consumed on discharge and regenerated on charge, so acid density tracks state of charge and can be measured with a hydrometer. In lithium-ion cells the electrolyte is (ideally) not consumed; lithium ions shuttle between host electrodes, a process called intercalation, and the voltage curve reflects how the host materials' chemical potential changes with lithium content.

The open-circuit voltage (OCV) is the terminal voltage with no current flowing, after rest. Under load the terminal voltage is lower:

$$ V_{terminal} = E_{oc} − I R_{int} − η $$

where R_{int} is internal resistance (electrolyte, electrodes, contacts, separator) and η collects kinetic overpotentials: extra voltage needed to drive the reactions at finite rate and to move ions through concentration gradients. On charge the signs reverse and terminal voltage exceeds E_{oc}. The gap between charge and discharge voltage at the same state of charge is a direct visual measure of loss: energy in is ∫V_{charge} I dt, energy out is ∫V_{discharge} I dt, and the difference is heat.

## Charge, capacity, and Faraday's law

Charge delivered is Q = ∫I dt, measured in ampere-hours (Ah): 1 Ah = 3600 C. Faraday's law ties charge to chemistry: one mole of electrons is 96 485 C ≈ 26.8 Ah. If each atom of active material gives up n electrons, the theoretical capacity per mole is 26.8n Ah. Lead (molar mass 207 g/mol, n = 2) therefore has a theoretical 53.6 Ah per 207 g, about 259 Ah/kg for the lead alone — before counting the positive electrode, electrolyte, separator, case, and the fact that only part of the material is usable. Real 12 V lead-acid batteries store roughly 30–40 Wh/kg; LFP cells roughly 90–160 Wh/kg at cell level. The gap between theoretical and practical specific energy is mostly inactive mass and incomplete utilisation, and it is why datasheet numbers, not reaction stoichiometry, size a system.

Energy is charge times voltage, integrated as voltage varies: E = ∫V dQ ≈ V_{nominal} × Ah for a first estimate. A 12 V, 100 Ah battery is nominally 1200 Wh; a 12.8 V, 100 Ah LFP battery is 1280 Wh. The nominal voltage is a label, not a promise: a lead-acid battery rests near 12.7 V full and 11.9 V empty, and sags below that under load. Multiplying nameplate Ah by nameplate volts gives a planning figure with an uncertainty of at least ±10 percent unless the discharge conditions are specified.

> **Misconception:** A battery stores electricity, like a tank stores water, and voltage is the pressure of the stored charge. A battery stores chemical free energy; charge itself is conserved and merely circulates. Voltage is set by the reaction's free energy per electron, not by how much charge is "inside". That is why a nearly empty lead-acid cell still shows about 1.95 V at rest while delivering almost no further useful energy, and why connecting batteries of different chemistries in parallel forces a compromise voltage neither was designed for.

## Worked examples

**Example 1 — Voltage from free energy.** A reaction transfers n = 2 electrons with ΔG = −394 kJ/mol. Then E = 394 000/(2 × 96 485) ≈ 2.04 V, matching a lead-acid cell. If the same energy were released with n = 1, the voltage would double to about 4.08 V but the charge per mole would halve; energy per mole is unchanged.

**Example 2 — Nernst shift.** A one-electron electrode reaction sees its reaction quotient rise by a factor of 100 during discharge. The potential shifts by −59 mV × log_{10}(100) = −118 mV. For a two-electron reaction the shift is half that, −59 mV. Small numbers, but multiplied across a 48 V bank of 24 lead-acid cells, a 59 mV per-cell shift is 1.4 V at the terminals.

**Example 3 — Terminal voltage under load.** A 12 V battery rests at 12.6 V, has R_{int} = 8 mΩ, and supplies 50 A with an additional overpotential of 0.15 V. Terminal voltage is 12.6 − 50 × 0.008 − 0.15 = 12.6 − 0.40 − 0.15 = 12.05 V. Power delivered is 50 × 12.05 ≈ 603 W; power lost internally is at least I²R_{int} = 2500 × 0.008 = 20 W, plus overpotential losses of 50 × 0.15 = 7.5 W.

## Exercises

1. A reaction has ΔG = −308 kJ/mol and n = 1. Find the cell voltage. How many such cells in series make a nominal 48 V bank, approximately?
2. Using reduction potentials Zn^{2+}/Zn = −0.76 V and Ag^{+}/Ag = +0.80 V, find the cell voltage and state which electrode is negative on discharge.
3. How many ampere-hours does one mole of aluminium (n = 3) deliver in theory? Aluminium's molar mass is 27 g/mol; find the theoretical Ah/kg.
4. A battery rests at 25.6 V (24 V nominal LFP), R_{int} = 15 mΩ. Find terminal voltage and delivered power at 40 A, neglecting overpotential.
5. A cell's reaction quotient changes by a factor of 10^{4} for a two-electron reaction at 25 °C. Find the voltage shift.
6. A 48 V, 200 Ah bank is advertised. Estimate nominal energy in kWh, and the charge in coulombs.

## Solutions

1. E = 308 000/96 485 ≈ 3.19 V. For 48 V, 48/3.19 ≈ 15 cells; in practice 16 LFP cells give 51.2 V nominal, marketed as a 48 V bank.
2. E = 0.80 − (−0.76) = 1.56 V. Zinc is oxidised, so zinc is the negative electrode on discharge.
3. Charge = 3 × 26.8 ≈ 80.4 Ah per mole. Per kilogram: 80.4/0.027 ≈ 2980 Ah/kg theoretical, before inactive mass.
4. V = 25.6 − 40 × 0.015 = 25.6 − 0.60 = 25.0 V. Power = 40 × 25.0 = 1000 W.
5. Shift = −(59 mV/2) × 4 = −118 mV.
6. Energy ≈ 48 × 200 = 9600 Wh = 9.6 kWh. Charge = 200 × 3600 = 720 000 C.

## Essay prompts

1. Explain, using ΔG = −nFE and the Nernst equation, why different chemistries have different nominal voltages and why voltage changes with state of charge. Why is the lead-acid voltage curve more informative about state of charge than the LFP curve?
2. A battery is not a tank of charge. Develop this statement: what is stored, what circulates, where the losses appear, and how terminal voltage under load differs from open-circuit voltage.
