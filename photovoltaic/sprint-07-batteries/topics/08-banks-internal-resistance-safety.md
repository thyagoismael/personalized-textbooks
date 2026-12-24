# Topic 8 — Battery Banks, Internal Resistance, and Safety

Single batteries rarely match a system's voltage and capacity, so cells and batteries are combined in series and parallel. The arithmetic is simple; the failure modes are not. Mismatched units share current unevenly, age unevenly, and can drive each other into overcharge or reversal. Internal resistance ties the electrical behaviour together, and stored energy plus low internal resistance make short circuits violent. This topic covers bank construction and the safety rules that follow from the physics. Work on battery banks beyond small low-voltage systems belongs with qualified professionals, and electrical installation work in Brazil falls under NR-10 requirements.

## Series and parallel arithmetic

Series: voltages add, ampere-hour capacity is that of the weakest unit, current is common. Four 12 V, 100 Ah batteries in series make 48 V, 100 Ah (4.8 kWh nominal). Parallel: capacity adds, voltage is common. Four in parallel make 12 V, 400 Ah (same 4.8 kWh). Series-parallel combinations scale both: two strings of four make 48 V, 200 Ah. Energy is conserved in the arithmetic; what changes is current for a given power, hence cable size and losses. A 3 kW load draws 250 A at 12 V, 125 A at 24 V, and 62.5 A at 48 V. That is why storage systems migrate to 48 V as power grows, and why 12 V systems suit only small loads.

Series strings are limited by their weakest cell. If one cell in a 24-cell lead-acid string has 10 percent less capacity, it reaches full first on charge (and gasses while others catch up) and empty first on discharge (and risks voltage reversal if discharge continues). Equalisation exists to correct drift in flooded strings. In lithium packs, the BMS monitors each cell or parallel group and balances them, because a single cell beyond 3.65 V or below cutoff damages the pack. Parallel strings share current in inverse proportion to their resistances; unequal cable lengths or corroded terminals unbalance sharing, so one string works harder and ages faster. Diagonal (balanced) cable take-off points and equal-length interconnects are the standard remedy. Mixing old and new batteries, or different capacities or chemistries, in one bank forces the weakest unit's limits on all and is generally prohibited by manufacturers.

## Internal resistance and short-circuit current

Internal resistance R_{int} sets voltage sag (ΔV = I R_{int}), heating (I²R_{int}), and fault current. A healthy 12 V, 100 Ah lead-acid battery may measure 5–10 mΩ; a 12.8 V LFP battery, 5–20 mΩ including BMS. Short-circuit current is approximately E_{oc}/R_{int}: 12.6 V across 6 mΩ is about 2100 A. That current melts tools, welds rings, and ignites insulation; the battery's low voltage does not make it safe. DC arcs, once struck, do not self-extinguish at current zero-crossings as AC arcs do, because there are no zero-crossings. Fuses or DC-rated breakers close to the battery terminal, insulated tools, eye protection, and removing jewellery are standard practice; fuse interrupt rating must exceed the prospective short-circuit current, which for large lithium banks can reach many kiloamperes.

Internal resistance rises with age, cold, and low SoC, and its measurement (a known load step, ΔV/ΔI) is a health indicator. A battery whose resistance has doubled from its new value will sag twice as much under motor surges and heat twice as much at the same current, even if its ampere-hour capacity still tests acceptably.

## Other hazards and siting

Flooded lead-acid emits hydrogen during charging, especially equalisation; enclosures need ventilation that prevents accumulation, and ignition sources must be kept away. Electrolyte is corrosive sulfuric acid; eye protection and neutralising procedure belong in the battery room, not in a manual nobody opens. Lithium packs can vent flammable gas and, in thermal runaway, burn intensely; siting away from sleeping areas and escape routes, on non-combustible surfaces, with manufacturer clearances, is prudent. Batteries are heavy: a 48 V lead-acid bank can exceed 200 kg, a floor-loading and handling problem. Terminals need covers against accidental shorts, cables need protection from abrasion and rodents, and polarity must be verified before connection — reverse connection destroys electronics instantly and can rupture batteries.

Disposal closes the loop. Lead-acid batteries are among the most recycled products in the world; the lead and acid must return to that chain, never to general waste. Lithium batteries require specialised recycling and must not be punctured, crushed, or burned. In Brazil, reverse-logistics obligations apply to battery suppliers; returning end-of-life units through the seller is the normal route.

Monitoring closes the loop between bank design and bank survival. String-current sensors reveal sharing drift before it destroys a string; per-cell voltage monitoring in lithium packs, and periodic individual cell readings in flooded lead-acid strings, reveal the weak unit while replacement of one unit is still possible. Temperature sensors on terminals detect loose connections, which heat as I²R at the contact and are a common ignition source in otherwise sound installations. A bank is therefore not a fit-and-forget component but a small chemical plant with instrumentation needs proportional to its stored energy: a 10 kWh bank stores 36 megajoules, comparable to the chemical energy in roughly a litre of petrol, released at whatever rate a fault allows.

> **Misconception:** Low voltage means low danger, so battery work needs no precautions, and parallel batteries always share current equally. A 12 V bank can deliver kiloamperes into a short, sustain a DC arc, and emit explosive gas while charging. Current sharing follows resistance, including cable and contact resistance, so installation geometry decides whether parallel strings age together or one dies early.

## Worked examples

**Example 1 — Bank configuration.** A system needs 48 V and about 10 kWh nameplate from 12 V, 100 Ah units (1.2 kWh each). Series strings of four give 48 V, 100 Ah (4.8 kWh). Two parallel strings give 48 V, 200 Ah (9.6 kWh) using eight units. At 50 percent DoD, usable energy is about 4.8 kWh before other corrections.

**Example 2 — Short-circuit current and fuse.** A 51.2 V LFP bank has R_{int} = 8 mΩ. Prospective short-circuit current ≈ 51.2/0.008 = 6400 A. A fuse protecting it needs a DC interrupt rating comfortably above 6.4 kA at system voltage, mounted close to the terminal so the unprotected cable length is minimal.

**Example 3 — Unequal sharing.** Two parallel strings have total resistances 10 mΩ and 15 mΩ (cables included) and together supply 100 A. Current divides inversely: string 1 carries 100 × 15/25 = 60 A, string 2 carries 40 A. The harder-worked string ages faster, its resistance rises, and sharing shifts — a slow divergence that balanced cabling prevents from starting.

## Exercises

1. Six 2 V, 500 Ah cells in series: state voltage, ampere-hours, and nominal energy. Two such strings in parallel?
2. A 2 kW load runs from 12 V, 24 V, and 48 V banks. Find currents, ignoring losses. Cable resistance is 10 mΩ total in each case; find voltage drop and loss power for each.
3. A battery rests at 25.6 V with R_{int} = 12 mΩ. Estimate short-circuit current. What fuse interrupt rating is appropriate?
4. Internal resistance measured by load step: voltage falls from 12.6 V to 12.1 V when current rises from 0 to 50 A. Find R_{int}. Repeat interpretation if the fall is to 11.6 V.
5. Three parallel strings, resistances 8, 10, and 12 mΩ, supply 150 A total. Find each string current.
6. A 48 V bank of 24 lead-acid cells has one cell at 1.8 V while others rest at 2.1 V. Find string voltage and explain the risk on discharge.

## Solutions

1. Series: 12 V, 500 Ah, 6 kWh. Two strings parallel: 12 V, 1000 Ah, 12 kWh.
2. Currents: 167 A, 83 A, 42 A. Drops at 10 mΩ: 1.67 V, 0.83 V, 0.42 V. Losses I²R: about 278 W, 69 W, 17 W. Higher voltage cuts loss quadratically for the same cable.
3. I_{sc} ≈ 25.6/0.012 ≈ 2130 A. Fuse DC interrupt rating should exceed this with margin, for example 5 kA class or higher per manufacturer guidance.
4. R = 0.5/50 = 10 mΩ. A fall to 11.6 V gives R = 1.0/50 = 20 mΩ, indicating an aged, cold, or discharged battery.
5. Conductances proportional to 1/8, 1/10, 1/12 = 0.125, 0.100, 0.0833; sum 0.3083. Currents: 150 × 0.125/0.3083 ≈ 60.8 A; 48.6 A; 40.5 A.
6. String voltage = 23 × 2.1 + 1.8 = 50.1 V. The weak cell empties first; continued discharge can drive it into reversal, permanently damaging it and limiting the whole string.

## Essay prompts

1. Series strings are limited by their weakest cell and parallel strings by resistance balance. Explain both, with numbers, and the installation practices that keep banks matched over years of service.
2. Low voltage, high energy: analyse battery hazards — short-circuit current, DC arcs, hydrogen, acid, thermal runaway, weight — and derive siting and protection rules from the physics.
