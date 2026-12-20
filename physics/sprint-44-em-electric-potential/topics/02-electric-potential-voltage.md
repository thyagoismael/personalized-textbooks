# Topic 2 — Electric Potential and Voltage

A 12 V car battery and a 12 V motorcycle battery do not store the same energy, yet both are honestly labelled 12 V. A Van de Graaff generator reaches 200,000 V and delivers a sting, not a funeral. Voltage alone tells you neither energy nor danger. What it tells you is energy per unit charge, and that ratio is exactly what makes it useful: it describes the electrical landscape before you decide how much charge to move through it.

Topic 1 defined potential energy U for a pair of charges. Now divide by one of the charges. The result belongs to the other charge's arrangement and to the point in space, ready for any test charge that arrives.

## Definition: potential is energy per charge

The **electric potential** V at a point is the potential energy per unit charge that a test charge q₀ would have at that point:

$$ V = U/q₀ $$

The SI unit is the **volt**: 1 V = 1 J/C. Potential is a scalar. It has sign but no direction, which is its great computational advantage over the field E: potentials add as ordinary numbers, fields add as vectors.

For a change of position, what matters is the **potential difference**, also called **voltage** between two points:

$$ ΔV = V_f − V_i = ΔU/q,   so   ΔU = q ΔV $$

Voltage is always between two points, even when sloppy language says "the voltage at this terminal". A voltmeter has two leads for this reason. It measures ΔV between its probes and ideally draws no current while doing so. When someone says a wire "is at 220 V", they mean 220 V relative to an agreed reference, usually earth ground. Change the reference and every V shifts by the same constant; every ΔV, and therefore every energy change and every physical prediction, stays the same.

This is the same freedom as altitude. Height above sea level is a convention; height difference between floors decides whether the lift motor does work. Electricians choose ground as sea level. Circuit designers choose a node called ground, often the negative battery terminal, and quote all other potentials from there. The physics lives in differences.

> **Misconception:** "Voltage flows through a wire." Voltage does not flow. Charge flows; current is charge per second. Voltage is a difference between points, like a height difference between reservoirs. Saying voltage flows is like saying altitude flows downhill. Water flows because of the altitude difference; charge flows because of the potential difference.

> **Misconception:** "High voltage means high energy and therefore deadly." Energy delivered is qΔV, and harm depends on current through the body, path, and duration. A static shock at 10,000 V moves microcoulombs: energy of order 0.01 J. Mains at 220 V can drive amperes continuously because the supply replaces charge as fast as it flows. Respect both numbers, confuse neither.

## Sign rules: who gains, who loses

ΔU = qΔV contains the whole sign story. A positive charge moving to lower potential (ΔV negative) loses potential energy; the field does positive work and the charge speeds up if free. A positive charge pushed to higher potential gains U; an external agent, such as a battery's chemistry or a generator, pays.

A negative charge reverses everything. An electron (q = −e) moving to higher potential loses U, because ΔU = (−e)(positive). Electrons in a circuit drift from low potential toward high potential inside a load? No: check carefully. Outside a battery, conventional current flows from + terminal (high V) to − terminal (low V). Electrons, being negative, drift the opposite way, from low V to high V, and lose potential energy as they go, delivering it to the load as heat and light. Inside the battery, chemistry pushes charge from low to high potential, restoring U. That loop is Topic 8.

Memorise the operational rule: free positive charges accelerate toward lower V; free negative charges accelerate toward higher V. Both move toward lower U. Nature minimises potential energy, not potential. Confusing V with U is the single most common sign error in this sprint, and it always involves a negative charge.

## Batteries, mains, and what the numbers mean

A battery is a charge pump with a fixed lift: it maintains a potential difference, its **electromotive force** or EMF, by chemical work. A 12 V battery does 12 J of work on each coulomb it pumps from its negative to its positive terminal. How many coulombs it can pump before its chemistry is exhausted is its capacity, quoted in ampere-hours: 1 Ah = 3600 C. A 12 V, 50 Ah car battery stores about 12 × 50 × 3600 = 2.16 × 10⁶ J, roughly 0.6 kWh. Voltage is the lift; ampere-hours are the amount of water; energy is the product.

Brazilian mains, 127 V or 220 V depending on the city, is alternating: the potential difference oscillates sinusoidally, and the quoted number is the root-mean-square value, chosen so that heating power matches a DC source of that voltage. Peak voltage is √2 times larger: 220 V RMS peaks near 311 V. Insulation and component ratings must survive the peak, a fact that destroys equipment when forgotten. For energy-per-charge reasoning in this sprint, treat quoted voltages as effective values unless a problem says peak.

Small voltages matter too. A nerve cell membrane maintains about −70 mV inside relative to outside, across a membrane about 5 nm thick. That is a field of order 10⁷ V/m, comparable to air breakdown, sustained by molecular machinery. Biology runs on potential differences as surely as a radio does.

## Potential versus field: landscape versus slope

Field E and potential V describe the same landscape differently. E is like the slope and downhill direction at a point; V is like the height. Topic 5 and Topic 6 make this precise with integrals and gradients. For now, hold two facts. First, a region can have V = 0 with E nonzero, and E = 0 with V nonzero; neither quantity's zero implies the other's. Second, because V is a scalar, computing V first and deriving E from it is often easier than adding field vectors. That strategy powers Topics 3, 6, and 7.

Units give a free check: E has units N/C, equivalently V/m. If a potential changes by 12 V over 3.0 mm, the average field magnitude is 12/0.0030 = 4000 V/m. Whenever a problem gives volts and metres, V/m is available; whenever it gives volts and coulombs, joules are available.

## Worked checks

**Check 1 — energy from voltage.** A charge of 3.0 μC moves through a potential drop of 220 V, from high to low. ΔU = qΔV = 3.0 × 10⁻⁶ × (−220) = −6.6 × 10⁻⁴ J. The field does +6.6 × 10⁻⁴ J of work. Small because the charge is small, not because 220 V is small.

**Check 2 — electron through 12 V.** An electron accelerated from rest through a potential rise of 12 V (toward higher V) gains K = e × 12 V = 12 eV = 1.92 × 10⁻¹⁸ J. Speed: v = √(2K/m) = √(2 × 1.92 × 10⁻¹⁸/9.11 × 10⁻³¹) ≈ 2.1 × 10⁶ m/s, about 0.7% of light speed. Twelve volts sounds trivial; for an electron it is fast. Mass matters.

**Check 3 — reference shift.** Points A and B have V_A = 5 V and V_B = −7 V relative to ground, so V_B − V_A = −12 V. Redefine ground 100 V higher: V_A = −95 V, V_B = −107 V, difference still −12 V. A charge moving A to B experiences identical ΔU. Absolute V is bookkeeping; ΔV is physics.

## Calculation exercises

1. A charge of 2.0 C gains 24 J of potential energy moving between two points. Find ΔV and state which point is at higher potential.
2. A charge of 3.0 μC moves from V = 220 V to V = 0. Find ΔU and the work done by the field.
3. An electron starts from rest and is accelerated through a potential rise of 12 V. Find its kinetic energy in joules and electron-volts, and its speed.
4. A proton moves from V = 500 V to V = 0, starting from rest. Find its kinetic energy gain and final speed. Compare with an electron through the same drop in speed terms only.
5. A 12 V battery is rated 50 Ah. Find the total charge it can pump and the stored energy in joules and kilowatt-hours.
6. A charge of −2.0 μC moves from V = −30 V to V = +50 V. Find ΔV, ΔU, and state whether the field or an external agent does positive net work if kinetic energy is unchanged.
7. A test charge of −2.0 mC has U = −4.0 × 10⁻³ J at a point. Find V at that point. What U would a +5.0 mC charge have there?
8. A cell membrane has ΔV = 70 mV across 5.0 nm. Estimate the field magnitude in V/m and compare with air breakdown, about 3.0 × 10⁶ V/m.

## Essay prompts

1. Explain to a shopkeeper why a 12 V car battery can weld a wrench across its terminals while a 10,000 V static shock cannot, using energy per charge, total charge available, and current. Which quantity does the damage in each case?
2. "This wire is at 220 V, so touching it gives you 220 V." Dismantle the sentence: relative to what, what does a voltmeter measure, and why can a bird sit on a high-voltage line?
3. Voltage is a scalar, field is a vector, yet both describe electrostatics. What does each make easy, what does each hide, and why would a physicist often compute V first?

## Solutions

1. ΔV = ΔU/q = 24/2.0 = +12 V. Final point is 12 V higher.
2. ΔV = −220 V. ΔU = 3.0 × 10⁻⁶ × (−220) = −6.6 × 10⁻⁴ J. Field work W = −ΔU = +6.6 × 10⁻⁴ J.
3. K = 12 eV = 12 × 1.602 × 10⁻¹⁹ = 1.92 × 10⁻¹⁸ J. v ≈ 2.1 × 10⁶ m/s.
4. K = e × 500 V = 500 eV = 8.01 × 10⁻¹⁷ J. v = √(2K/m_p) = √(2 × 8.01 × 10⁻¹⁷/1.673 × 10⁻²⁷) ≈ 3.1 × 10⁵ m/s. An electron through 500 V reaches about 1.3 × 10⁷ m/s, faster by √(m_p/m_e) ≈ 43.
5. Q = 50 × 3600 = 1.8 × 10⁵ C. Energy = QV = 1.8 × 10⁵ × 12 = 2.16 × 10⁶ J = 0.60 kWh.
6. ΔV = +80 V. ΔU = (−2.0 × 10⁻⁶)(80) = −1.6 × 10⁻⁴ J. U decreases, so the field does positive work; a slow external agent would do negative work, holding the charge back.
7. V = U/q = (−4.0 × 10⁻³)/(−2.0 × 10⁻³) = +2.0 V. For +5.0 mC: U = qV = 5.0 × 10⁻³ × 2.0 = +1.0 × 10⁻² J.
8. E ≈ ΔV/d = 0.070/(5.0 × 10⁻⁹) = 1.4 × 10⁷ V/m, about five times air breakdown. Membranes sustain it because they are not air; breakdown fields are material properties.

## Summary

Electric potential V = U/q is energy per unit charge, measured in volts (J/C); voltage is a potential difference between two points, reference-dependent in absolute value but physical in difference. ΔU = qΔV governs all sign questions: free charges move toward lower U, positive toward lower V, negative toward higher V. You can now convert between volts, joules, and coulombs, read a battery label as lift times capacity, and reject "voltage flows" language. Forward: Topic 3 computes V from point charges by scalar superposition, the easiest calculation in electrostatics.
