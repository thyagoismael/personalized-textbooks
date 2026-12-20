# Topic 4 — Rotating Black Holes: The Kerr Solution, Ergosphere, and No-Hair

Real black holes spin. The stars that collapse to form them rotate, the gas that feeds them orbits, and mergers deliver angular momentum, so the non-rotating Schwarzschild solution is an idealisation. Roy Kerr found the rotating solution in 1963, and it is richer: the horizon shrinks as spin increases, a new region called the ergosphere appears outside the horizon where nothing can stand still, stable orbits move closer in, and rotational energy can in principle be extracted. Remarkably, all of this complexity is still described by just three numbers. This topic introduces spin, the ergosphere, frame dragging, and the no-hair theorem that makes black holes simultaneously the simplest and the most extreme objects in physics.

## Spin and the Kerr geometry

A rotating black hole is characterised by its mass M and angular momentum J. The dimensionless spin parameter is

$$ a∗ = cJ/(GM²) $$

which general relativity restricts to the range −1 to +1 for a horizon to exist. At a∗ = 0 we recover Schwarzschild. As |a∗| increases toward 1, the horizon radius (in the usual coordinates) shrinks from r_s = 2GM/c² toward GM/c², half its Schwarzschild value, for an extremal, maximally spinning hole. Beyond |a∗| = 1 the Kerr solution has no horizon and would expose a naked singularity; whether nature permits this is the cosmic censorship question, and the working assumption is that it does not. Astrophysical black holes are expected to have spins anywhere in the allowed range: accretion from a disk tends to spin a hole up toward a∗ ≈ 1, while mergers and chaotic accretion episodes can spin it down or reorient it. Measurements of accreting stellar-mass black holes often find high spins, a∗ above 0.9 in some systems, though the methods carry systematic uncertainties.

Spin moves the orbital landmarks of Topic 3. For prograde orbits — orbiting in the same sense as the hole rotates — the ISCO moves inward from 6GM/c² at zero spin to GM/c² at extremal spin, where it coincides in coordinate radius with the horizon (though the proper distance remains finite). For retrograde orbits it moves outward, to 9GM/c² at extremal spin. Because a closer ISCO means more binding energy released, the accretion efficiency rises from 5.7 percent for a non-rotating hole to a maximum of

$$ η_max = 1 − 1/√3 ≈ 0.42 $$

for an extremal prograde disk. Forty-two percent of infalling rest mass converted to radiation is the highest efficiency of any known steady process, and the high efficiencies inferred for some quasars are evidence that their black holes spin rapidly.

## The ergosphere and frame dragging

Outside a Kerr horizon lies the **ergosphere**, a region bounded internally by the horizon and externally by the static limit, which touches the horizon at the poles and reaches out to 2GM/c² at the equator. Inside the ergosphere, spacetime is dragged around so strongly that no observer can remain at fixed angular position relative to distant stars: every worldline must rotate in the sense of the hole's spin. This is **frame dragging** (the Lense–Thirring effect) in its extreme form. Around Earth the same effect exists but is tiny — Gravity Probe B measured the dragging of gyroscopes by the rotating Earth at the level of tens of milliarcseconds per year. Near a spinning black hole it is compulsory motion.

The ergosphere's name comes from the Greek for work: because the geometry there permits states of negative energy as measured from far away, energy can be extracted from the hole's rotation. In the Penrose process, a particle splits inside the ergosphere; one fragment falls in on a negative-energy trajectory, reducing the hole's mass and spin, while the other escapes with more energy than the original particle brought in. The maximum extractable fraction, reached by spinning an extremal hole down to zero, is 1 − 1/√2 ≈ 29 percent of its mass-energy. The electromagnetic version of this idea, the Blandford–Znajek mechanism, in which magnetic fields threading the horizon tap the spin, is the leading explanation for the powerful jets of Topic 3. Black holes are not only energy sinks; spinning ones are flywheels.

## No-hair: three numbers suffice

The **no-hair theorem** states that a stationary black hole in general relativity is completely described by mass, spin, and electric charge — and astrophysical holes are expected to be essentially neutral, since any charge quickly attracts opposite charge from surrounding plasma. Everything else about the collapsed matter — its composition, magnetic fields, whether it was made of stars or antimatter — is hidden behind the horizon and leaves no imprint on the exterior geometry. The Kerr metric with the measured M and a∗ is therefore a complete, falsifiable prediction for the spacetime: orbital frequencies, light bending, shadow shape, and gravitational-wave ringdown tones must all match the same two parameters. This is what makes black holes such clean tests of general relativity. Any extra structure — a surface, a modification of gravity, a new field — would show up as inconsistency between measurements that the Kerr description forces to agree.

Charge is retained in the theory (the Kerr–Newman solution) but is negligible in practice. Even a modest charge would produce electric fields strong enough to pull in neutralising charge from the environment or to discharge through pair production. When astronomers quote a black hole's parameters, they mean mass and spin.

## Singularities and interiors, with caution

The Kerr interior is mathematically stranger than Schwarzschild's: the singularity is a ring, and the maximal extension of the solution contains regions with closed timelike curves, where time travel would be possible in principle. These features are almost certainly artefacts of extending an idealised, eternal, perfectly symmetric solution beyond its domain. A real black hole formed by collapse has a different interior history, and instabilities are expected to destroy the delicate inner-horizon structure. The safe statements are the exterior ones, which are tested by observation; the deep interior of Kerr is a warning about trusting exact solutions where their assumptions fail, not a prediction of time machines.

> **Misconception:** A spinning black hole is like a spinning ball with a surface moving at some speed, and the ergosphere is a region where matter is flung outward. There is no material surface; the horizon's "rotation" is a property of the geometry, quantified by how the horizon's generators twist, with an angular velocity that reaches c²/(2GM) for an extremal hole. And the ergosphere does not fling anything out — infall through it to the horizon remains possible and common. What it forbids is standing still: everything there must co-rotate, which is precisely what allows rotational energy to be tapped.

## Worked examples

**Example 1 — Spin of a stellar-mass hole.** A 10 M_sun black hole with a∗ = 0.9 has angular momentum J = a∗GM²/c = 0.9 × 6.67 × 10⁻¹¹ × (1.99 × 10³¹)²/(3.00 × 10⁸) ≈ 7.9 × 10⁴³ kg m²/s. The extremal value for this mass, a∗ = 1, is 8.8 × 10⁴³ kg m²/s. For comparison, the Sun's spin angular momentum is about 2 × 10⁴¹ kg m²/s: the black hole, a million times smaller in radius, carries hundreds of times more angular momentum.

**Example 2 — Efficiency and quasar fuel.** A quasar radiates 10³⁹ W. If its black hole spins near maximally with η = 0.42, the required accretion rate is Ṁ = L/(ηc²) = 10³⁹/(0.42 × 9.00 × 10¹⁶) ≈ 2.6 × 10²² kg/s ≈ 0.42 M_sun per year. At the Schwarzschild efficiency 0.057 the same luminosity needs about 3.1 M_sun per year (Topic 3). High spin is economical: the hole grows more slowly for the same light output, which matters for models of how billion-solar-mass holes assembled.

**Example 3 — Extractable rotational energy.** An extremal Kerr hole of 10 M_sun stores up to 29 percent of its mass-energy in rotation: E_rot ≈ 0.29 × 10 × 1.99 × 10³⁰ × 9.00 × 10¹⁶ ≈ 5.2 × 10⁴⁷ J. That is comparable to the total energy radiated in gravitational waves by the GW150914 merger (Topic 7). Real extraction via jets proceeds far more gently, but the reservoir explains how jets can remain powerful for millions of years.

## Exercises

1. Compute the extremal angular momentum J_max = GM²/c for Sagittarius A∗ (4.3 × 10⁶ M_sun).
2. A black hole has a∗ = 0.5. Qualitatively, where do its prograde and retrograde ISCOs lie relative to 6GM/c², and what happens to accretion efficiency for a prograde disk compared with 5.7 percent?
3. Using η_max = 0.42, how much mass must be accreted to radiate 10⁵⁴ J, roughly the output of a bright quasar over its lifetime? Express in M_sun.
4. The horizon angular velocity of an extremal hole is Ω_H = c³/(2GM). Evaluate it for a 10 M_sun hole and for Sagittarius A∗, as rotations per second (Ω/2π).
5. Explain why astrophysical black holes are expected to have negligible electric charge, even though charge is allowed by the no-hair theorem.
6. Frame dragging around Earth is measured in milliarcseconds per year, yet inside an ergosphere co-rotation is compulsory. What physical quantity differs so enormously between the two situations?

### Solutions

1. J_max = 6.67 × 10⁻¹¹ × (4.3 × 10⁶ × 1.99 × 10³⁰)²/(3.00 × 10⁸) ≈ 1.6 × 10⁵⁵ kg m²/s. The a∗ = 1 bound scales as M², so supermassive holes store colossal angular momentum.
2. Prograde ISCO moves inward from 6GM/c² (toward GM/c² at extremal spin); retrograde moves outward (toward 9GM/c²). A prograde disk therefore extends deeper, releases more binding energy, and exceeds 5.7 percent efficiency, rising toward 42 percent as a∗ approaches 1.
3. M = E/(ηc²) = 10⁵⁴/(0.42 × 9.00 × 10¹⁶) ≈ 2.6 × 10³⁷ kg ≈ 1.3 × 10⁷ M_sun. Even at maximum efficiency, a bright quasar's lifetime output requires accreting ten million Suns.
4. For 10 M_sun: Ω_H = (3.00 × 10⁸)³/(2 × 6.67 × 10⁻¹¹ × 1.99 × 10³¹) ≈ 1.02 × 10⁴ rad/s, about 1600 rotations per second. For Sagittarius A∗, scaling by 1/M gives Ω_H ≈ 0.024 rad/s, one rotation per roughly 260 s. The horizon of a stellar-mass hole twists thousands of times per second.
5. Surrounding plasma contains both signs of charge. A charged hole attracts opposite charge and repels like charge, neutralising itself quickly; strong fields also trigger pair production that discharges it. Equilibrium charge is therefore tiny, and M and a∗ suffice.
6. Compactness and spin relative to the maximum: Earth has GM/(Rc²) ≈ 7 × 10⁻¹⁰ and rotates far below breakup, so dragging is a minute correction. A Kerr hole has compactness of order unity and a∗ possibly near 1, so the dragging term in the metric rivals the time term itself, producing the ergosphere.

## Essay prompts

1. The no-hair theorem says a black hole is described by mass, spin, and charge alone. Explain why this makes black holes powerful tests of general relativity, and describe what an observation violating no-hair would look like.
2. Compare the Penrose process and accretion as ways of extracting energy from a black hole system. Where does the energy come from in each case, and what limits each efficiency?
