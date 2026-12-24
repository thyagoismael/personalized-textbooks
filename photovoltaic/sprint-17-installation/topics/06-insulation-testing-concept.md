# Topic 6 — Insulation Testing: The Concept

Insulation keeps live conductors from touching earthed metalwork, other circuits and people. Insulation resistance testing verifies that separation by applying a DC test voltage and measuring the resulting leakage resistance. In PV systems it catches crushed cables, abraded insulation, water ingress, faulty connectors and damaged module backsheets before they become earth faults, fires or shock hazards. This topic explains the concept, expected magnitudes and interpretation. Performing insulation tests — which involve applying hundreds of volts and working on string wiring — is qualified work with rated instruments and procedures from current standards.

The physics is Ohm's law at high resistance. A tester applies, for example, 500 V or 1,000 V DC (test voltage selected per standards and equipment ratings) between the circuit conductors and earth, and measures current. Resistance = voltage / current. Sound insulation measures in megohms: at 1,000 V, a resistance of 10 megohm passes 0.1 mA. Damaged or wet insulation may measure in kilohms: 50 kilohm at 1,000 V passes 20 mA — a leakage that protection may detect, that wastes power, and that indicates a fault path which can worsen into arcing or shock risk. Acceptance criteria in standards are typically of order 1 megohm or higher for such circuits, with the exact value, test voltage and method taken from the current applicable text; the concept is that megohms mean sound, kilohms mean investigate.

What is tested: DC string circuits to earth, AC circuits to earth, and between circuits where required, with sensitive electronics disconnected or protected as manufacturers instruct — an insulation tester can damage inverter input circuitry if applied incorrectly, which is one reason procedure matters. Testing is done before energisation, after installation work that could damage cables, and during fault-finding when earth-fault alarms occur. A system that trips on wet mornings and recovers when dry is announcing an insulation fault that water completes; insulation testing, ideally correlated with weather, localises it.

Interpretation uses comparison and trend. Strings of similar length in the same array should measure similarly; one string at 0.4 megohm among others at 50 megohm is faulty even if it passes a minimum criterion. Baseline values at commissioning, recorded with test voltage, temperature and humidity conditions, make later degradation visible. Insulation resistance falls with temperature and moisture, so a single low reading on a humid morning is investigated, not automatically condemned — and never ignored because the system still produces power.

Fault mechanisms the test catches map to earlier topics: cable pinched under a module clamp (Topic 3), insulation abraded on a sharp tile edge (PV-016, Topic 7), connector admitting water, rodent gnawing, UV-embrittled non-rated cable, screw driven through a hidden cable. Each begins as high-resistance leakage and can progress to low-resistance earth fault. In DC systems, earth faults are especially insidious: a single fault may not trip anything, leaving the array referenced to earth at one point; a second fault creates a short circuit through earth paths never designed to carry it, with arcing and fire risk. Insulation monitoring in inverters watches for this continuously in operation; pre-energisation testing ensures the system starts sound.

Safety of the test itself: the tester charges cable capacitance, which must discharge after testing; string conductors remain live from the modules in daylight regardless of the tester; test voltage applied to a circuit someone else is handling is a shock hazard. Qualified procedure controls all three. Owners should know the test exists, expect recorded results in commissioning documentation, and understand that an earth-fault alarm is a stop-and-call-professional event, not a reset-and-ignore event.

Numbers for intuition: a 600 V string with insulation resistance to earth of 20 megohm leaks 600 / 20,000,000 = 0.03 mA — negligible. At 100 kilohm, leakage is 6 mA and dissipation at the fault point is V × I = 600 × 0.006 = 3.6 W concentrated in damaged insulation — enough to carbonise material progressively, lowering resistance further in a thermal runaway of the fault. That progression, from megohms to kilohms to arc, is what testing and monitoring interrupt.

Test voltage selection balances detection against damage. Higher test voltage stresses insulation closer to operating conditions and reveals weaknesses that low voltage misses, but exceeding equipment ratings damages electronics and can harm sound insulation. Standards and manufacturers specify test voltages and connection points for PV arrays, cables and equipment, including whether modules are tested as strings, how inverter inputs are protected, and discharge procedures after testing. The qualified tester follows those specifications for the actual equipment; generic values from awareness material, including the illustrative 500 V and 1,000 V figures in this topic, are not instructions. Recording test voltage with every result is essential, because resistance values at different test voltages are not directly comparable.

Long-term insulation health is monitored by inverter insulation monitoring before and during operation, earth-fault alarms, and periodic professional testing where maintenance plans require. Trending matters: a string falling from 80 megohm at commissioning to 8 megohm at year five, then 0.9 megohm at year seven, is announcing progressive damage while still producing power. Intervention at the trend stage is a planned repair; intervention after the fault carbonises into an arc is an emergency. Owners enable trending by keeping baseline records, reporting alarms promptly, and never resetting earth-fault protection repeatedly to restore production.

Owners should understand alarm language without acting on it electrically. Earth-fault, insulation or residual-current alarms indicate leakage paths that professional testing localises; production may continue or stop depending on protection design. Recording alarm time, weather and recent work, photographing displays, and calling the installer promptly gives the professional diagnostic data. Resetting repeatedly, ignoring alarms because power still flows, or opening equipment to look are the three owner behaviours that convert a diagnosable fault into damage or danger.

> **Misconception:** "Insulation testing is a formality; new cable is always fine." Installation itself damages insulation — pinching, abrasion, screws, water entry at connectors — and new systems are exactly where workmanship faults hide. The test verifies the as-installed system, not the cable as it left the factory.

## Worked examples

**Example 1 — Leakage from resistance.** Test voltage 1,000 V, measured resistance 5 megohm: leakage = 1,000 / 5,000,000 = 0.2 mA. At 200 kilohm: 5 mA. At 20 kilohm: 50 mA, a serious fault. The tester turns invisible insulation condition into a number with orders of magnitude of dynamic range.

**Example 2 — String comparison.** Four strings measure 80, 65, 90 and 0.6 megohm at the same test voltage and conditions. Three are sound and consistent; the fourth, two orders of magnitude lower, has a fault — crushed cable or wet connector — even before comparing with any absolute criterion. Localise by sectional testing under professional procedure.

**Example 3 — Fault heating.** String voltage 450 V, insulation fault resistance fallen to 30 kilohm. Leakage = 450/30,000 = 15 mA. Power at fault = 450 × 0.015 = 6.75 W in a small damaged volume. Carbonisation lowers resistance, raising current and power — the progression to arcing that monitoring must catch early.

## Exercises

1. Test voltage 500 V, resistance 2 megohm. Leakage current? At 50 kilohm?
2. String voltage 550 V, insulation resistance 10 megohm. Operating leakage and fault-point power if that resistance were concentrated at one fault.
3. Strings measure 40, 55, 48 and 3 megohm. Interpretation and next step?
4. Why can an insulation tester damage electronics, and what procedural control prevents it?
5. A system alarms earth fault only after rain. Mechanism and professional response? Why is repeated resetting wrong?
6. Acceptance criterion (illustrative) 1 megohm at 1,000 V test. Maximum leakage current at criterion. A string measures 0.8 megohm: pass or investigate?

## Solutions

1. At 2 megohm: 500/2,000,000 = 0.25 mA. At 50 kilohm: 500/50,000 = 10 mA.
2. Leakage = 550/10,000,000 = 0.055 mA. Power = 550 × 0.000055 = 0.03 W — negligible, sound insulation.
3. Three strings consistent and sound; 3 megohm string is an order of magnitude lower — investigate for localised damage or moisture even if above a minimum criterion. Sectional professional testing localises it.
4. Test voltage (500–1,000 V DC) can exceed ratings of inverter/control electronics connected to the circuit. Procedure disconnects or protects sensitive equipment and follows manufacturer instructions for test points and voltage.
5. Water completes a leakage path through damaged insulation or a connector; drying temporarily restores resistance. Response: professional insulation testing and fault localisation, repair of damaged component. Repeated resetting leaves a progressing fault energised, risking arcing, fire and shock.
6. Leakage at criterion = 1,000/1,000,000 = 1 mA. At 0.8 megohm the string fails the illustrative criterion: investigate and repair before energisation; do not average it away against other strings.

## Essay prompts

1. Insulation resistance from megohms to kilohms: test concept, fault mechanisms, progression to arcing, and the roles of pre-energisation testing and continuous monitoring.
2. Interpretation is comparison: string-to-string consistency, baseline records, weather correlation. Why is a single pass/fail number insufficient?
