# Topic 3 — Fission Reactors: From Heat to Electricity

A fission power reactor is, thermodynamically, a heat engine with an extraordinary boiler. Fission heats fuel; coolant carries the heat to a steam cycle; steam drives a turbine and generator. The nuclear part replaces the furnace, but the rest — pumps, heat exchangers, turbines, condensers, cooling towers — is recognisable power-plant engineering, constrained by one extra requirement: the heat source keeps producing decay heat after shutdown and contains radioactive material that must never be released. This topic follows the energy from fuel pellet to grid, using the pressurised water reactor, the world's most common design, as the reference.

## The core: fuel, cladding, coolant

Fuel is typically uranium dioxide, UO_{2}, pressed and sintered into ceramic pellets about a centimetre across, enriched to 3–5 percent ^{235}U. Ceramic oxide is chosen because it tolerates very high temperatures (melting near 2800 °C), retains fission products reasonably well, and does not react violently with water. Pellets are stacked inside tubes of zirconium alloy cladding, chosen because zirconium absorbs few neutrons and resists corrosion. Hundreds of such fuel rods form an assembly; a large core holds roughly 150–200 assemblies and 80–100 tonnes of uranium. The geometry is a compromise: rods spaced so water between them moderates neutrons and removes heat, yet compact enough for a practical pressure vessel.

In a pressurised water reactor (PWR), water at about 15.5 MPa — roughly 155 times atmospheric pressure — circulates through the core, entering near 290 °C and leaving near 325 °C, remaining liquid because of the pressure. This primary loop passes through a steam generator, where a separate secondary loop boils at lower pressure to make steam for the turbine. The two-loop design keeps radioactive primary water inside containment and lets the turbine hall be conventional. In a boiling water reactor (BWR), water boils directly in the core at about 7 MPa and the steam goes straight to the turbine: simpler, but the turbine then handles slightly radioactive steam and the core contains steam voids whose feedback must be managed. Both are light-water reactors and together dominate the world fleet of roughly 440 operating power reactors.

## Thermal efficiency and power density

Steam conditions set efficiency. A PWR secondary side produces saturated steam near 280 °C, so thermal efficiency is about 33 percent: a 3000 MW thermal core delivers about 1000 MW electric, rejecting 2000 MW to the condenser cooling water. This is lower than a modern gas plant at up to about 60 percent, because reactor outlet temperatures are limited by materials and safety, not by thermodynamics alone. Designs cooled by gas, liquid metal, or molten salt can run hotter and more efficiently, at the price of other engineering difficulties.

Core power density is high: 3000 MW in a core volume of roughly 30 m^{3} is about 100 MW per cubic metre, or 100 kW per litre. Fuel pellet centres may reach 1000–1500 °C while cladding surfaces stay near coolant temperature; the steep gradient exists because UO_{2} conducts heat poorly. The binding constraints are usually not melting but avoiding cladding dryout or departure from nucleate boiling, where a steam film insulates the rod and temperatures spike. Heat flux at the rod surface is of order 1 MW/m^{2}. Every safety analysis ultimately asks whether cooling can be maintained under failures, because decay heat alone — initially about 6–7 percent of full power, or roughly 200 MW in this example — will destroy an uncooled core within hours.

## Control in practice

Operators control reactivity with three tools. Control rods of neutron-absorbing material (boron carbide, hafnium, or silver–indium–cadmium) insert or withdraw to make coarse and rapid changes and to shut the reactor down: full insertion, called a scram or reactor trip, inserts large negative reactivity within seconds. Soluble boron dissolved in the primary coolant provides slow, uniform reactivity control over weeks, compensating fuel burnup; its concentration is gradually reduced through the cycle. Temperature feedback does the fine regulation automatically: if grid demand raises steam flow, the core cools slightly, reactivity rises through the negative temperature coefficient, and power increases to match. A power reactor is thus largely self-regulating around its set point, with operators supervising rather than continuously steering.

Two fission products complicate control. Xenon-135 has an enormous thermal absorption cross section, about 2.6 × 10^{6} barns, and is produced both directly and by decay of iodine-135. After a power reduction or shutdown, xenon first builds up — peaking roughly 10 hours after shutdown — and can temporarily prevent restart, the famous xenon dead time. Samarium-149 is a stable poison that accumulates to an equilibrium. These poisons consume reactivity that fuel design must budget for, and xenon spatial oscillations in large cores require careful power-distribution monitoring.

## Burnup and refuelling

Fuel stays in the core for several years, typically three cycles of 18–24 months each, with about a third of assemblies replaced at each refuelling outage. Burnup measures energy extracted per tonne of initial heavy metal, in gigawatt-days per tonne. Modern PWR fuel reaches discharge burnups around 50 GWd/t, meaning one tonne of fuel has delivered 50 × 24 = 1200 GWh of heat. Compare the theoretical maximum: fissioning all heavy nuclei in a tonne would give roughly 950 GWd/t, so 50 GWd/t corresponds to fissioning about 5 percent of the heavy atoms — consistent with starting enrichment near 5 percent, supplemented by plutonium bred and burned in place. Higher burnup improves fuel economics but stresses cladding with radiation damage, fission-gas pressure, and corrosion; materials, not neutron physics, set the limit.

During operation the fuel composition evolves. ^{235}U depletes; ^{238}U captures neutrons to breed ^{239}Pu, which then fissions and by end of cycle may supply roughly a third of the power. Fission products accumulate, absorbing neutrons and generating decay heat and radioactivity. The spent fuel that emerges is intensely radioactive and hot, and begins the journey described in Topic 8: pool cooling for years, then dry casks, then geological disposal or reprocessing.

## Other reactor families

Other families — heavy-water, gas-cooled, sodium-cooled fast, molten-salt, and small modular reactors — trade neutron economy, temperature, coolant chemistry, and safety philosophy differently; none escapes decay heat, radiation damage, or the need for containment.

> **Misconception:** A nuclear plant's cooling towers and white plumes are radioactive steam escaping. The plume is ordinary water vapour from the condenser cooling circuit, which never contacts the core; in a PWR even the turbine steam is in a separate loop from primary coolant. Radioactivity is confined by successive barriers — ceramic fuel, cladding, primary pressure boundary, and containment building. The visible plume signals rejected heat, the unavoidable two-thirds of thermal power that thermodynamics denies to the turbine.

## Worked examples

**Example 1 — Efficiency and waste heat.** A reactor produces 3400 MW thermal at 34 percent efficiency. Find electric output and rejected heat, and the cooling-water flow needed if cooling water warms by 10 °C (specific heat 4186 J/kg/K). Electric: 0.34 × 3400 ≈ 1156 MW. Rejected: 3400 − 1156 ≈ 2244 MW. Flow: mass rate = 2.244 × 10^{9}/(4186 × 10) ≈ 53,600 kg/s, about 54 m^{3}/s — a respectable river. This is why large plants sit on coasts, lakes, or rivers, or use cooling towers that reject heat to air by evaporation.

**Example 2 — Cycle burnup.** A core with 90 tonnes of heavy metal runs at 3000 MW thermal for 540 days between refuellings. What average burnup increment does the whole core accumulate, and why is discharge burnup higher? Energy = 3 GW × 540 d = 1620 GWd. Per tonne: 1620/90 = 18 GWd/t per cycle. Assemblies stay for about three cycles, accumulating roughly 54 GWd/t, consistent with discharge burnup near 50 GWd/t after accounting for power sharing and capacity factor below 100 percent.

**Example 3 — Decay heat after trip.** Estimate decay heat of a 3000 MW thermal reactor at shutdown (6.5 percent), after one hour (about 1.5 percent), and after one day (about 0.4 percent). Values: 195 MW, 45 MW, and 12 MW. Even a day after shutdown, the core generates heat comparable to a large industrial boiler, with no chain reaction running. Cooling must therefore continue for years at declining rates, and loss of cooling — not the chain reaction — is the central severe-accident threat.

## Exercises

1. A 1000 MW electric plant at 33 percent efficiency runs at 90 percent capacity factor for a year. Compute thermal power, annual electric energy in TWh, and mass of heavy nuclei fissioned per year (use Example 3 of Topic 1: about 3.2 kg/day at 3000 MW thermal).
2. Primary coolant flows at 15,000 kg/s with specific heat about 5500 J/kg/K at operating conditions and warms by 35 K across the core. What thermal power does this carry?
3. Why does a PWR need a pressuriser and thick pressure vessel, while a BWR operates at lower pressure? What does each design gain and lose?
4. Xenon-135 peaks about 10 hours after shutdown. Explain the iodine–xenon chain responsible, and why a reactor shut down briefly may be unable to restart for a day.
5. Fuel enriched to 4.5 percent is discharged at 50 GWd/t. Estimate what fraction of initial ^{235}U atoms fissioned, given plutonium supplies part of the energy. State your assumptions.
6. A core power density is 100 kW/litre. Compare with a coal boiler furnace and a human body (about 100 W in 70 litres) in W/litre, and comment on why heat removal dominates reactor design.

### Solutions

1. Thermal power ≈ 1000/0.33 ≈ 3030 MW. Annual energy = 1 GW × 8760 h × 0.90 ≈ 7.9 TWh. Fissioned mass ≈ 3.2 kg/day × 365 × 0.90 ≈ 1050 kg, about one tonne per year.
2. Power = 15,000 × 5500 × 35 ≈ 2.9 × 10^{9} W, about 2900 MW thermal, matching a large PWR. The huge flow at modest temperature rise is characteristic of water cooling.
3. The PWR keeps primary water liquid at 325 °C, requiring about 15.5 MPa and a massive forged vessel, but isolates radioactivity from the turbine and avoids core boiling. The BWR boils at about 7 MPa with a thinner vessel and no steam generators, but sends core steam to the turbine and must control void feedback.
4. Fission produces iodine-135 (half-life 6.6 h), which decays to xenon-135 (half-life 9.2 h), a powerful absorber also burned away by neutron capture during operation. After shutdown the burn-off stops while iodine keeps feeding xenon, so xenon rises for roughly 10 hours, inserting negative reactivity that may exceed available rod worth until it decays.
5. 50 GWd/t is about 5.3 percent of the roughly 950 GWd/t from fissioning everything, so about 5.3 percent of heavy atoms fissioned. Initial ^{235}U is 4.5 percent of atoms; if plutonium supplied one third of fissions, ^{235}U fissions are about 3.5 percent of heavy atoms, meaning roughly 80 percent of the initial ^{235}U was consumed, the rest remaining or captured. Assumptions: constant 200 MeV per fission and the stated plutonium share.
6. Reactor: 100,000 W/litre. Human: about 1.4 W/litre. The reactor is roughly 70,000 times more power-dense than a body, and far above chemical furnaces per unit volume. Concentrated heat in a small, radioactive, must-not-melt volume is the core engineering problem; the chain reaction itself is comparatively easy to stop.

## Essay prompts

1. A PWR is a steam plant wrapped around a nuclear boiler. Trace the energy flow from fission fragment to grid, identifying where each conversion loss occurs and which losses are set by thermodynamics versus materials limits.
2. Compare light-water, heavy-water, and fast-breeder reactors as answers to the same neutron-economy problem. What does each optimise, what does each sacrifice, and why did light water win commercially despite needing enrichment?
