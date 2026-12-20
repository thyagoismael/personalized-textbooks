# Topic 8 — The Electron-Volt and Energy Accounting in Circuits

An electron falling through one volt gains a defined packet of energy, and that packet, the electron-volt, is the currency of atomic, nuclear, and semiconductor physics. A lamp on 220 V mains converts electrical potential energy to light and heat at a rate set by voltage times current. Both statements are ΔU = qΔV wearing work clothes. This topic connects the electrostatics of the sprint to particles and to circuits, where potential differences are maintained by sources and spent by loads.

Nothing new is introduced physically. What is new is scale fluency: converting between joules, electron-volts, volts, coulombs, watts, and kilowatt-hours without losing powers of ten, and reading a circuit as an energy ledger per unit charge.

## The electron-volt

One **electron-volt**, symbol eV, is the kinetic energy gained by a charge of magnitude e accelerated through a potential difference of one volt:

$$ 1 eV = e × 1 V = 1.602 × 10⁻¹⁹ J $$

It is a unit of energy, not voltage, despite the name. A proton through 500 V gains 500 eV; an alpha particle, charge 2e, through 500 V gains 1000 eV; an electron through 500 V gains 500 eV. Energy gain in eV equals charge in units of e times voltage in volts. That one-line conversion runs particle accelerators: a 1 MV accelerator gives protons 1 MeV, alpha particles 2 MeV, and fully stripped carbon ions, charge 6e, 6 MeV per ion.

Scales to memorise. Thermal energy k_B T at room temperature, 300 K, is about 0.026 eV. Chemical bonds are a few eV. Ionising hydrogen takes 13.6 eV. Visible photons carry 1.6 to 3.1 eV. X-ray tubes at 60 kV produce photons up to 60 keV. Nuclear binding is MeV per nucleon; fission releases about 200 MeV per nucleus. The eV ladder spans chemistry to nuclear physics with one unit, which is why joules, with their 10⁻¹⁹ clutter, are abandoned at these scales.

Speed from energy: K = (1/2)mv² classically, so v = √(2K/m). Electron through 100 V: K = 100 eV = 1.602 × 10⁻¹⁷ J, v ≈ 5.9 × 10⁶ m/s, 2% of light speed. Through 5000 V: v ≈ 4.2 × 10⁷ m/s, 14% of light speed, where relativistic correction is a few percent and growing. Above roughly 50 keV for electrons, use relativistic K = (γ − 1)mc², with electron rest energy mc² = 511 keV. Protons, 1836 times heavier, stay classical to much higher voltages: 2 MeV proton speed is about 2.0 × 10⁷ m/s, under 7% of light speed. Knowing when the classical formula expires is part of using it.

> **Misconception:** "Electron-volt measures voltage for electrons." It measures energy. The volt in the name records how the energy was delivered, charge times potential difference. A 9 V battery does not contain 9 eV; it contains chemical energy able to give each electron passing through it 9 eV, for as many electrons as its capacity allows.

## Energy accounting around a circuit

A circuit is a loop where a source lifts charge to higher potential and loads let it fall, converting potential energy to other forms. Per unit charge, the ledger balances: sum of potential rises equals sum of potential drops around any closed loop. This is Kirchhoff's voltage law, and it is energy conservation divided by charge. It will be formalised in the circuits sprint; here, read it as bookkeeping you already understand.

Power is energy per time. Charge per time is current I, energy per charge is ΔV, so

$$ P = I ΔV $$

watts = amperes times volts. A load at 220 V drawing 0.50 A consumes 110 W. Over one hour that is 110 Wh = 0.11 kWh, the unit on an electricity bill: 1 kWh = 3.6 × 10⁶ J. A 12 V battery supplying 2.0 A delivers 24 W; in one hour it pumps 7200 C and delivers 12 × 7200 = 86,400 J. Every number cross-checks through q, ΔV, and t.

Inside the source, chemistry or a generator does work pushing charge from low to high potential, against the field. That work per charge is the EMF. In the load, the field does work on charge moving high to low, and collisions with the material convert ordered kinetic energy to heat, or a motor converts it to mechanical work, or an LED to photons of energy roughly e times its forward voltage, which is why blue LEDs need about 3 V and red about 2 V: photon energy sets the voltage scale.

> **Misconception:** "Current is used up by the load, so less returns to the battery." Charge is conserved; current in a series loop is the same everywhere. What the load consumes is potential energy per charge. Electrons return to the source at low potential, carrying less energy, not fewer in number. Voltage drops; current persists.

## Where the energy travels

A subtle point worth stating plainly: energy in a circuit is not carried as kinetic energy of drifting electrons. Drift speeds in copper wire are millimetres per second; kinetic energy of drift is negligible. Energy flows in the electromagnetic field around the conductors, guided by them, from source to load at near light speed. The potential-difference ledger gives correct totals without this picture, but the picture explains why a lamp lights instantly when switched, though no electron has travelled from switch to lamp. Fields, again, are where the energy lives, as Topic 1 hinted for stored energy.

For practical estimation, the ledger suffices. Battery energy: volts times ampere-hours gives watt-hours. Mains cost: kilowatts times hours gives kilowatt-hours, times tariff gives reais. Heating: P = IΔV, and with Ohm's law preview, ΔV = IR, so P = I²R, the Joule heating that sizes wires and fuses. A fuse is a deliberate weak link that melts when I²R heating exceeds design; it protects wiring, not appliances, and its rating is a current, because heating depends on current through fixed resistance.

## Worked checks

**Check 1 — electron gun.** Electrons accelerated through 5000 V in an old television tube: K = 5000 eV = 8.01 × 10⁻¹⁶ J each. Speed classically √(2K/m) ≈ 4.2 × 10⁷ m/s. Beam current 1.0 mA means power P = IΔV = 0.001 × 5000 = 5.0 W delivered to the screen as light and heat. Per-electron energy and total power are separate ledgers; both come from ΔV.

**Check 2 — household load.** Lamp 220 V, 0.50 A: P = 110 W. Five hours nightly for 30 days: energy = 0.110 kW × 150 h = 16.5 kWh. At a tariff of, say, R$0.80 per kWh, cost about R$13. The physics ends at kilowatt-hours; tariffs are policy, but the multiplication is yours to check on any bill.

**Check 3 — thermal scale.** k_B T at 300 K = 1.381 × 10⁻²³ × 300 = 4.14 × 10⁻²¹ J = 0.026 eV. A 1 eV bond is about 40 times thermal energy, stable at room temperature. A 0.026 eV process is thermally accessible. Comparing any microscopic energy with 0.026 eV instantly judges whether room-temperature thermal motion can drive it.

## Calculation exercises

1. An electron is accelerated through 5000 V. Find K in eV and joules, and its speed classically. What fraction of light speed (3.00 × 10⁸ m/s) is that?
2. A proton is accelerated through 2.0 MV. Find K in MeV and joules, and its speed.
3. A 12 V battery supplies 2.0 A for 1.0 h. Find charge pumped, energy delivered in joules and watt-hours, and power.
4. A lamp at 220 V draws 0.50 A. Find power, and energy used in 5.0 h in kWh and joules.
5. Compute k_B T in eV at 300 K and at 6000 K (Sun surface). Compare with hydrogen ionisation, 13.6 eV.
6. An X-ray tube operates at 60 kV. Find the maximum photon energy in keV and joules. Why is it a maximum, not a fixed value?
7. How much charge must pass through a 9.0 V source to deliver 18 J? How many electrons is that?
8. An electron accelerated through 100 V enters a region and stops by collisions, heating the target. Find its speed before stopping and the heat deposited per electron. If 10¹⁵ electrons per second arrive, find heating power.

## Essay prompts

1. Explain the electron-volt to a shopkeeper using a ramp and a ball, then state where the analogy breaks for a negative charge. Why do atomic physicists prefer eV to joules?
2. "The battery's current gets used up in the lamp." Refute with charge conservation and the per-charge energy ledger. What exactly decreases around the loop, and what restores it?
3. A blue LED needs about 3 V, a red LED about 2 V, and neither lights at 1 V however much current the supply could deliver. Explain using photon energy and eV, and predict the forward voltage of an ultraviolet LED emitting 3.5 eV photons.

## Solutions

1. K = 5000 eV = 8.01 × 10⁻¹⁶ J. v ≈ 4.2 × 10⁷ m/s, about 0.14c. Relativistic correction is a few percent.
2. K = 2.0 MeV = 3.20 × 10⁻¹³ J. v = √(2K/m_p) ≈ 2.0 × 10⁷ m/s, about 0.065c.
3. Q = It = 2.0 × 3600 = 7200 C. Energy = QΔV = 86,400 J = 24 Wh. Power = IΔV = 24 W.
4. P = 110 W. Energy in 5.0 h: 0.55 kWh = 0.55 × 3.6 × 10⁶ ≈ 1.98 × 10⁶ J.
5. At 300 K: 0.026 eV. At 6000 K: 20 times larger, about 0.52 eV. Both well below 13.6 eV; thermal ionisation of hydrogen needs far higher temperatures or the tail of the distribution, which is why the Sun's surface is mostly neutral hydrogen.
6. Maximum photon energy 60 keV = 9.6 × 10⁻¹⁵ J. An electron converts all its kinetic energy to one photon only in a single head-on collision; usually it loses energy in several steps, producing lower-energy photons and heat. Hence a spectrum up to the endpoint.
7. Q = Energy/ΔV = 18/9.0 = 2.0 C. Electrons: N = 2.0/1.602 × 10⁻¹⁹ ≈ 1.25 × 10¹⁹.
8. v ≈ 5.9 × 10⁶ m/s. Heat per electron = 100 eV = 1.602 × 10⁻¹⁷ J. Power = 10¹⁵ × 1.602 × 10⁻¹⁷ ≈ 0.016 W. Check by P = IΔV: I = 10¹⁵e per second = 1.6 × 10⁻⁴ A; P = 1.6 × 10⁻⁴ × 100 = 0.016 W. Consistent.

## Summary

The electron-volt, 1.602 × 10⁻¹⁹ J, is energy per elementary charge per volt, the scale unit from thermal motion (0.026 eV) through chemistry (eV) to nuclear physics (MeV). Circuits are per-charge energy ledgers: sources lift charge through EMF, loads drop it, P = IΔV, and kilowatt-hours total the bill. You can now convert particle energies and speeds, audit battery and mains energy, and refute current-consumption language. Forward: the evaluation tests the whole sprint; next node, em-capacitors-dielectrics, stores energy in fields between plates, and em-circuits formalises the ledger.
