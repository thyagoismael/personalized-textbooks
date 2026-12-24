# Topic 3 — Fuses and DC Overcurrent Protection

A fuse is a calibrated weak link: a metal element that melts under sustained overcurrent, interrupting the circuit. In photovoltaic DC circuits fuses protect cables and modules against backfeed from parallel strings and against battery or inverter fault contributions. DC interruption is harder than AC because there is no natural current zero; a fuse or breaker must be rated for the DC voltage and prospective current, or an arc sustains inside the device. Selection is therefore a ratings exercise — voltage, current, breaking capacity, time-current characteristic — performed to standards by qualified professionals.

## How a fuse operates

Fuse element heating follows I²t; at modest overloads melting takes seconds to minutes, at short-circuit currents milliseconds. The time-current curve states melting and total clearing time against current, with manufacturing tolerance bands. Rated current is the current carried indefinitely under stated conditions without deterioration; conventional fusing current, at which operation within a stated time is assured, is higher. Ambient temperature derates fuses too: a fuse in a hot combiner box on a roof carries less than its laboratory rating. After operation, a fuse must be replaced with the identical type and rating; substituting a larger fuse or a wire link defeats the protection design and is a recognised fire cause in investigations.

## Why photovoltaic strings need fuses only sometimes

A single string cannot produce much more than its short-circuit current, about 1.1 times operating current, so a fuse in series with one string alone never sees enough current to operate on array faults. With N parallel strings, a faulted string can be backfed by the other N−1 strings: backfeed current approaches (N−1)·I_sc. If that exceeds the module's maximum series fuse rating or the cable ampacity, string fuses are required. With two strings, backfeed is about one I_sc, generally within module ratings, and string fuses are often unnecessary; with three or more, they commonly are. The arithmetic is simple and decisive, and it must use module I_sc corrected for irradiance and the manufacturer's maximum fuse rating from the datasheet, not a generic value.

## DC voltage and breaking capacity ratings

A fuse rated 250 V AC may be wholly unsuitable for 600 V DC: AC arcs extinguish at current zero 120 times per second at 60 Hz, while DC arcs persist and must be stretched, cooled, and deionised by fuse filler and element design. Photovoltaic fuses are a specific class (gPV) rated for DC voltage, low overcurrent operation, and the small fault currents arrays produce — they must operate reliably at currents only modestly above rating, unlike general-purpose fuses that may require larger multiples. Breaking capacity must exceed prospective fault current at the fuse location, including battery contribution where batteries connect, since a battery bank can deliver kiloamperes into a DC fault, utterly unlike an array.

## Placement, polarity, and maintenance

Fuses protect the cable downstream of their location against sources upstream; placement follows source location. In combiner boxes, string fuses sit where parallel strings join. Fuse holders must be rated for DC voltage and current, and fuses must not be pulled under load unless the holder is load-break rated — drawing a DC arc by hand is a burn hazard. Blown-fuse indication, spare fuses of correct type, and labelling are maintenance design, not accessories. A system that silently loses one string to a blown fuse loses yield for months if monitoring does not alarm per-string or per-input; protection and monitoring design interact.

The string-fuse decision arithmetic is:

$$ I_{backfeed} ≈ (N-1) × 1.25 × I_{sc,module},     fuse required if  I_{backfeed} > min(I_{module,max fuse}, I_{cable}) $$

with factors per applicable standard. Example: modules I_sc = 13 A, maximum series fuse 25 A, four parallel strings. Backfeed ≈ 3 × 1.25 × 13 ≈ 48.8 A, far above 25 A, so string fuses are required, rated above normal string current with continuous factor (1.25 × 13 ≈ 16.3 A, so a 20 A gPV fuse, within module maximum) and voltage rating above maximum string open-circuit voltage at coldest temperature. Every term in that sentence is a datasheet or standard lookup; none is guesswork.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move fuse rating relative to array and cable currents by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around fuse rating relative to array and cable currents. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** Any fuse of the right ampere rating protects a DC circuit. Voltage rating, DC versus AC rating, breaking capacity, and time-current class are equally decisive. An AC-only fuse in a high-voltage DC string can sustain an internal arc and fail to clear, converting a protection device into an ignition source.

## Worked examples

**Example 1 — Two versus four strings.** Modules: I_sc = 11 A, max series fuse 20 A. Two parallel strings: backfeed ≈ 1 × 1.25 × 11 = 13.8 A, below 20 A; string fuses generally not required on this criterion. Four strings: backfeed ≈ 3 × 1.25 × 11 = 41.2 A, above 20 A; string fuses required. The threshold is arithmetic, not preference.

**Example 2 — Fuse rating selection.** String I_sc = 13.5 A. Continuous design current = 1.25 × 13.5 ≈ 16.9 A. Module maximum fuse = 25 A. A 20 A gPV fuse sits above design current and below module maximum: acceptable on current. Voltage rating must exceed cold-corrected string V_oc; for V_oc,STC = 1,000 V string with cold correction to 1,100 V, a 1,500 V class device or a correctly rated 1,100 V-plus device is required — a 1,000 V fuse is under-rated.

**Example 3 — Battery fault contrast.** A 48 V battery bank with internal plus cable resistance totalling 0.01 Ω can deliver prospective fault current near 48/0.01 = 4800 A. DC protection near batteries needs breaking capacity in kiloamperes, unlike array-side fuses. Same nominal system, opposite fault regimes; device selection must follow the source.

## Exercises

1. Modules I_sc = 12 A, max series fuse 25 A. Determine, for N = 2, 3, and 5 parallel strings, whether string fuses are required by the backfeed criterion (factor 1.25).
2. String I_sc = 14 A, module max fuse 30 A. Choose a plausible gPV fuse rating and justify both bounds.
3. A string has V_oc = 850 V at standard conditions; cold correction raises it 12 percent. State minimum fuse voltage rating class needed.
4. A fuse rated 32 A AC 250 V is proposed for a 700 V DC combiner. List the rating mismatches.
5. Battery bank 51.2 V nominal, fault-loop resistance 0.008 Ω. Estimate prospective fault current and state the protection implication.
6. A combiner box ambient reaches 65 °C; fuse derating factor at that ambient is 0.85 (teaching value). What laboratory-rated fuse current is needed to carry 17 A design current?

## Solutions

1. Backfeed: N=2: 15 A (below 25, not required); N=3: 30 A (above 25, required); N=5: 60 A (required).
2. Design current = 1.25 × 14 = 17.5 A. Fuse must exceed this (with derating) and not exceed 30 A: 20 A or 25 A gPV plausible; 20 A preferred for tighter protection if derating allows.
3. Cold V_oc ≈ 850 × 1.12 = 952 V. Fuse DC voltage rating must exceed this: 1,000 V class minimum, with standard margin as applicable.
4. Voltage rating far below circuit voltage; AC rating does not imply DC interruption capability; breaking capacity and gPV class unverified. Not acceptable; use DC-rated gPV device of adequate voltage and breaking capacity.
5. I_f ≈ 51.2/0.008 = 6400 A. Protection near the battery needs kiloampere DC breaking capacity and suitably rated holders/cables, selected by a qualified professional.
6. Required rating ≥ 17/0.85 = 20 A, so a 20 A fuse (subject to module maximum and standard sizes).

## Essay prompts

1. Explain why string fuses are needed only above a calculable number of parallel strings, and how gPV fuses differ from general-purpose fuses.
2. Contrast fault currents from a photovoltaic array, the grid, and a battery bank, and derive the protection-device requirements in each location.
