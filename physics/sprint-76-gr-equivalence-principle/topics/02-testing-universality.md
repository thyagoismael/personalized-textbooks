# Topic 2 — Testing the Universality of Free Fall

Topic 1 ended with a claim: m_g/m_i is the same for every material. Claims in physics earn their keep by surviving attempts to kill them, and few claims have been attacked as ingeniously as this one. The experimental history runs from Galileo's inclined planes to a satellite in orbit comparing titanium and platinum test masses while falling around Earth for years. The result, so far, is always the same: no difference, at ever finer precision. This topic explains how such tests work, defines the standard measure of a possible violation, and shows why a null result at one part in 10¹⁵ is not a boring non-event but one of the strongest constraints on new physics that exists.

## The Eötvös parameter

Suppose two bodies A and B fall in the same gravitational field with accelerations a_A and a_B. Any inequality signals composition-dependent m_g/m_i. Experimenters package the result as the dimensionless **Eötvös parameter**:

$$ η(A,B) = 2(a_A − a_B)/(a_A + a_B) $$

For small differences η is just the fractional difference in acceleration, Δa/a, and equally the fractional difference in m_g/m_i between the two materials. η = 0 is the equivalence principle. A measurement η = (0.3 ± 1.0) × 10⁻¹³ says: the accelerations agree to about a part in 10¹³, with the central value consistent with zero. Reporting η, rather than raw accelerations, lets experiments across three centuries be compared on one scale.

## Torsion balances: turning a difference into a twist

Dropping objects and timing them is hopeless at high precision: the fall is over in seconds, and vibrations swamp the signal. The classic solution, due to Loránd Eötvös around 1900, is a **torsion balance**: a horizontal beam hung from a thin fibre, with test masses of different composition at its ends. The trick is to use a horizontal gravitational pull. The Sun pulls both masses toward itself; Earth, rotating, carries the laboratory around. If the two materials responded to the Sun's gravity with slightly different accelerations, the beam would experience a net torque twisting the fibre, modulated with a 24-hour period as the laboratory rotates relative to the Sun's direction. A mirror on the fibre and a light beam turn a microscopic twist into a measurable spot displacement. Eötvös reached η sensitivity around 10⁻⁸ to 10⁻⁹. Later groups — Dicke's at Princeton, Braginsky's in Moscow, and the Eöt-Wash group in Seattle — refined the idea with rotating turntables, better fibres, and new material pairs, pushing laboratory tests to about 10⁻¹³.

The design lesson is general: do not measure a huge quantity (g itself) and look for a tiny difference. Arrange a **null experiment**, where the expected signal is exactly zero and any nonzero reading, at a known modulation frequency, is the effect sought. Systematics that do not share the modulation average away.

## Falling in orbit: MICROSCOPE

The French space agency satellite MICROSCOPE (2016–2018) put the torsion idea into free fall. Two concentric cylindrical test masses, one titanium alloy and one platinum alloy, orbited Earth inside the satellite, which used tiny thrusters to shield them from drag — a drag-free satellite falling around Earth with its test masses floating inside. If titanium and platinum fell toward Earth at different rates, the masses would drift apart along the direction to Earth, rotating at the orbital frequency; electrostatic sensors measured the force needed to keep them centred. The final result constrained η for titanium versus platinum at the level of a few parts in 10¹⁵, roughly a hundred times tighter than ground experiments. In acceleration terms, a difference of 10⁻¹⁵ × 9.8 m/s² ≈ 10⁻¹⁴ m/s² would have shown up: over one orbit of about 6000 s, a free drift of (1/2)(10⁻¹⁴)(6000)² ≈ 1.8 × 10⁻⁷ m, under a micrometre, detected electrostatically.

## Other arenas: Moon, atoms, antimatter

**Lunar laser ranging.** Reflectors left on the Moon by Apollo missions bounce laser pulses from Earth; timing the round trip measures the Earth–Moon distance to millimetres. Earth and Moon both fall toward the Sun. If their m_g/m_i differed — they have different compositions, and different fractions of gravitational self-energy — the Moon's orbit would distort toward or away from the Sun with a monthly signature. No distortion is seen, constraining η at about 10⁻¹³ for whole planets, and testing the strong equivalence principle of Topic 7.

**Atom interferometry.** Laser pulses split a cloud of cold atoms into two quantum paths and recombine them; the interference phase measures the atoms' free-fall acceleration. Comparing rubidium and potassium atoms, or two isotopes, tests universality for quantum objects, reaching around 10⁻¹² and improving.

**Antimatter.** In 2023 the ALPHA experiment at CERN released antihydrogen atoms from a magnetic trap and observed them fall downward, with acceleration consistent with ordinary gravity within about 25 percent. Crude by torsion-balance standards, but it excluded the exotic possibility that antimatter falls up. Future experiments aim at percent and then parts-per-million precision.

## Why null results matter

Many proposed extensions of physics — extra fields coupling to composition, some string-theory-inspired models, certain dark-energy candidates — generically predict η somewhere between 10⁻⁶ and 10⁻¹⁵. Each order of magnitude of null result kills a family of theories or forces their parameters into corners. The equivalence principle is thus not merely a foundation stone of general relativity; it is an active experimental frontier. A single reproducible nonzero η would be revolutionary: gravity would couple to something besides mass-energy, and the geometric picture of Topic 8 would need revision.

A useful way to feel the scale: η = 10⁻¹⁵ means that if two test masses fell for the age of the universe under 1 g, their separation would grow by only about a few hundred metres — yet the experiments detect the effect in hours to years by modulating the signal and integrating. Precision here is not brute force; it is the art of arranging that everything except the sought effect cancels.

> **Misconception:** "They tested it, it holds, so the question is closed." A null result is a bound, not a proof: η is smaller than about 10⁻¹⁵ for the materials tested, not known to be exactly zero. Physics has been surprised before at the next decimal place. The honest statement is that universality holds to a stated precision, for stated materials, in stated fields — and that precision is what theories must respect.

## Worked examples

**Example 1 — Reading an η bound.** Suppose η(Be, Ti) = (−0.2 ± 2.8) × 10⁻¹³. The central value is consistent with zero (it is far smaller than the uncertainty). The accelerations of beryllium and titanium toward the Sun agree fractionally to a few parts in 10¹³. With solar gravitational acceleration at Earth a ≈ 5.9 × 10⁻³ m/s², the allowed difference is Δa ≈ ηa ≈ 3 × 10⁻¹³ × 5.9 × 10⁻³ ≈ 1.8 × 10⁻¹⁵ m/s².

**Example 2 — Solar pull check.** The Sun's gravitational acceleration at Earth's orbit: a = GM_sun/r² with GM_sun = 1.33 × 10²⁰ m³/s² and r = 1.50 × 10¹¹ m. Then a = 1.33 × 10²⁰/2.25 × 10²² = 5.9 × 10⁻³ m/s², as used above. This is the centripetal acceleration keeping Earth in orbit: v²/r with v = 29.8 km/s gives (2.98 × 10⁴)²/1.50 × 10¹¹ = 5.9 × 10⁻³ m/s². Consistent — Earth is in free fall toward the Sun, which is exactly why torsion balances can use the Sun as their source.

**Example 3 — Drift in orbit.** Two test masses in a drag-free satellite differ in acceleration by Δa = 10⁻¹⁴ m/s². If unconstrained for t = 1000 s, their separation changes by (1/2)Δa t² = 0.5 × 10⁻¹⁴ × 10⁶ = 5 × 10⁻⁹ m = 5 nm. MICROSCOPE instead applied measured electrostatic forces to hold the masses centred, converting an impossible displacement measurement into a force measurement at a known frequency.

## Exercises

1. Bodies A and B fall with a_A = 9.8000000001 m/s² and a_B = 9.8000000000 m/s². Compute η(A,B) approximately.
2. A torsion balance uses the Sun as source (a = 5.9 × 10⁻³ m/s²) and can detect a differential acceleration of 10⁻¹⁶ m/s². What η sensitivity does that correspond to? Why use the Sun rather than Earth as the source in a ground laboratory?
3. Why does a rotating turntable or orbital motion help a null experiment? Name two systematic effects it suppresses and explain how.
4. Lunar laser ranging: the Earth–Moon distance is 3.84 × 10⁸ m. How long does a laser pulse take for the round trip? Timing to 10 picoseconds corresponds to what distance precision?
5. Antihydrogen fell with acceleration between about 0.75g and 1.25g. Express this as a bound on η(antihydrogen, hydrogen), roughly. Why is this weak bound still scientifically important?
6. A proposed theory predicts η = 10⁻¹² for aluminium versus platinum. Which experiments described here could detect or exclude it, and which could not?

### Solutions

1. Δa = 10⁻¹⁰ m/s², mean a ≈ 9.8 m/s², so η ≈ Δa/a ≈ 10⁻¹⁰/9.8 ≈ 1.0 × 10⁻¹¹.
2. η ≈ Δa/a = 10⁻¹⁶/5.9 × 10⁻³ ≈ 1.7 × 10⁻¹⁴. Earth's pull in the laboratory is vertical, along the fibre, producing no torque about it; the Sun's pull has a horizontal component that rotates through the laboratory frame daily, giving a modulated torque. (Earth's field is also partly cancelled by the laboratory's own support forces — the balance is not in free fall toward Earth.)
3. The sought signal appears at a known frequency (turntable rotation, orbital frequency, or one cycle per day). Slow drifts, thermal creep, and constant torques sit at zero frequency and can be filtered out; effects fixed in the laboratory frame do not mimic a signal rotating relative to the source direction. Lock-in detection at the modulation frequency averages noise down over many cycles.
4. Round trip 2 × 3.84 × 10⁸ m at c = 3.00 × 10⁸ m/s takes 2.56 s. Distance precision from timing: Δx = c Δt/2 = 3.00 × 10⁸ × 10⁻¹¹/2 = 1.5 × 10⁻³ m, about a millimetre.
5. η ≈ Δa/a could be as large as about 0.25 in magnitude — a bound at the tens-of-percent level. It matters because it tested a qualitatively new case: antimatter, where some speculations predicted repulsion ("falling up"), which would mean η ≈ 2. Excluding that, even crudely, closed a conceptual loophole; precision can now improve.
6. MICROSCOPE-class satellite tests (10⁻¹⁵) and the best torsion balances (10⁻¹³) would detect or exclude 10⁻¹² easily. Atom interferometry at 10⁻¹² is marginal. Lunar ranging tests Earth–Moon composition, not aluminium–platinum, so it constrains the theory only indirectly. Antimatter tests are far too crude.

## Essay prompts

1. Explain the logic of a null experiment using the torsion balance: why is measuring "nothing, at a known frequency" more powerful than measuring g very accurately for two materials separately?
2. "Every decade, equivalence tests improve by roughly an order of magnitude and find nothing; the money would be better spent elsewhere." Argue for or against, using what a nonzero η would imply and what theories the null results constrain.
