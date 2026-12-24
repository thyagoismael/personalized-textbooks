# Topic 1 — Mounting Types: Roof, Ground and Beyond

A mounting system holds modules at a chosen tilt and azimuth, transfers wind and weight loads into a structure, survives decades of weather, and allows maintenance access. Choosing among mounting types is choosing how those four jobs are done and what they cost. This sprint teaches the engineering reasoning at awareness level: recognising types, estimating loads, and judging a site. Physical installation on roofs, and any structural modification, belong to qualified professionals working under current standards (PV-017, PV-018).

**Flush roof mounting** fixes rails parallel to a pitched roof, modules typically 50–150 mm above the roof surface. It is the commonest residential type: low wind exposure because the array hugs the roof, no extra land, and tilt inherited from the roof pitch — often 15–30°, close enough to optimal in sunny latitudes that the energy penalty versus ideal tilt is a few percent. Its constraints are roof condition, orientation, shading from chimneys and neighbouring buildings, and the ventilation gap: a small gap means hotter cells. Raising modules from 50 mm to 150 mm above the roof can cool cells by several degrees, worth roughly 1–2% energy at a −0.38%/°C coefficient, at the cost of slightly higher wind load on the fixings.

**Tilted roof mounting** uses triangular frames to add tilt above a flat or low-slope roof. It buys optimal tilt and better ventilation, and pays with higher wind uplift, more material, and row-spacing requirements to avoid self-shading (Topic 5). On a flat roof, rows tilted at 20° need pitch roughly 2.5–3 times the row's sloped width to avoid winter shading at mid-latitudes, so ground coverage ratio — module area divided by roof area — falls to about 0.35–0.45. A flat roof of 60 m² might host only 60 × 0.40 = 24 m² of modules, about 5.0 kWp at 21% efficiency, where a pitched roof of the same footprint could host nearly twice that.

**Ground mounting** fixes posts into soil or concrete footings, with rails above. It frees orientation and tilt completely, eases cleaning and maintenance at ground level, allows larger arrays, and avoids roof-condition questions. It costs land, foundations, longer cable runs, fencing or security in some settings, and vegetation management under the array. Ground coverage ratio with tilted rows is similar to flat roofs, about 0.4–0.5, so a 10 kWp array (about 48 m² of modules) needs roughly 100–120 m² of land including row spacing and access. Where land is cheap and roof is unsuitable, ground mounting is often the rational choice; where land is a garden the owner values, the trade is visible and must be explicit.

**Specialised types** include carport and pergola structures (modules as a roof over parking or patio, dual use of area, higher steel cost per watt), building-integrated modules (replacing roofing material, aesthetic and waterproofing complexity), floating arrays on reservoirs (cooling benefit, mooring and electrical-safety complexity), and tracking mounts that follow the sun. Single-axis trackers, rotating east–west through the day, can add roughly 15–25% annual energy per module in sunny climates at the cost of moving parts, land spacing and maintenance; dual-axis adds a little more and is rarely economic for flat-plate modules. Tracking changes the sizing arithmetic of PV-015 — higher effective PSH, flatter daily profile — and is mainly a utility-scale choice.

Material choice interacts with environment. Aluminium rails and stainless fasteners resist corrosion in coastal air; galvanised steel is cheaper and strong but needs coating integrity at cut edges and drilled holes. Dissimilar metals in contact in the presence of moisture form galvanic couples — aluminium against bare steel in salt air is a classic slow failure — so isolators and compatible fastener materials are specified, not improvised. Design life expectations are 25 years or more, matching modules; a mounting system that corrodes in year 12 forces a full array removal to repair, costing far more than the material saving.

Cost framing, generic teaching values: flush roof mounting hardware might run R$ 250–450 per kWp, tilted frames R$ 400–700 per kWp, ground-mount structure with foundations R$ 600–1,100 per kWp, carport structures several times that because they are buildings. These are order-of-magnitude figures for comparing options, not quotations. The comparison that matters is cost per delivered kWh over life, including the energy differences from tilt, ventilation and shading — a cheaper mount that shades or overheats the array can be the expensive option.

Orientation freedom differs sharply by type and feeds directly into yield. Flush mounting inherits roof azimuth and pitch; a roof facing 40 degrees off optimal loses perhaps 6–8% annual energy, compensable by an extra module where area allows. Tilted frames on flat roofs choose azimuth freely but pay row-spacing area. Ground mounts choose everything and pay land and foundations. Carports choose orientation within parking geometry and gain dual use. The design comparison therefore never asks which mount is best in abstract; it asks, for this site, load and budget, which combination of capacity, yield per module, structure cost, land or roof consumption and maintenance access delivers the required energy at least lifetime cost and risk. Writing those five quantities for two candidate types, as the exercises practise, usually makes the decision obvious — and exposes when a preference is aesthetic rather than engineering, which the owner may still choose, knowingly and at a stated price.

Future expansion belongs in mounting choice. Rails that can extend, roof area reserved in the layout, ground-mount rows that can lengthen, and inverter headroom or a documented replacement path all cost little at design time and much to retrofit. Conversely, a mount that fills every usable square metre for a load that will grow forces a second structure later. The layout drawing should show the expansion area explicitly, even if the decision is that none exists. Owners who state growth plans during survey — air conditioning, vehicle charging, workshop loads — allow the mount to be chosen for the system they will need, not only the system they first buy.

> **Misconception:** "Mounting is just brackets; any structure that holds the modules up is fine." The mount is a structural system carrying wind uplift that can exceed the array's weight several times over (Topic 3), in weather, for decades, often above people's heads. Undersized fixings, corroding materials and ignored roof condition are how arrays become hazards. Choosing and verifying the mounting type is engineering; improvising it is gambling.

## Worked examples

**Example 1 — Flat-roof capacity.** Flat roof 12 m × 8 m = 96 m², setbacks reduce usable area to 80 m². Tilted rows at ground coverage ratio 0.42 give module area 33.6 m², array = 33.6 × 0.21 = 7.06 kWp. Flush mounting on a pitched roof of 80 m² usable at coverage 0.85 would give 68 m² of modules, 14.3 kWp — the flat roof's tilt freedom costs half the capacity.

**Example 2 — Ventilation gain.** Raising modules improves cell temperature from 63 °C to 58 °C at noon conditions. Energy gain ≈ 5 × 0.38% = 1.9% on hot sunny hours; weighted over the year, perhaps 1.2%. On a system delivering 6,600 kWh/year that is about 80 kWh/year, worth R$ 64/year at R$ 0.80/kWh — small, but free if the taller mount costs little more.

**Example 3 — Ground-mount land.** Target 8 kWp, modules 21% efficient: module area = 8/0.21 = 38.1 m². At ground coverage ratio 0.45, land for rows = 84.7 m²; add 20% access and perimeter: about 102 m². Cable run to the house, say 25 m, must be included in voltage-drop and cost calculations (PV-015, Topic 6).

## Exercises

1. A pitched roof has 35 m² usable, coverage ratio 0.85, modules 21% efficient. Maximum array kWp? A flat roof of the same usable area at coverage 0.40: maximum kWp?
2. A tracker adds 20% annual energy per module but structure and maintenance add R$ 900/kWp over fixed mounting. Fixed system yield 1,480 kWh/kWp/year, energy value R$ 0.80/kWh. Extra energy value per kWp per year and simple payback of the tracker premium?
3. Carport structure costs R$ 2,400/kWp versus flush roof R$ 350/kWp, for 5 kWp. Extra cost? What non-energy benefit must justify it?
4. Modules at 21% efficiency, ground coverage 0.45. Land needed (rows only) for 15 kWp?
5. Ventilation improvement cools cells by 3 °C during hours producing 70% of annual energy. Coefficient −0.40%/°C. Approximate annual energy gain percentage.
6. A coastal site: aluminium rails with plain steel bolts, no isolators. Identify the failure mechanism and the design response.

## Solutions

1. Pitched: 35 × 0.85 × 0.21 = 6.25 kWp. Flat tilted: 35 × 0.40 × 0.21 = 2.94 kWp.
2. Extra energy = 0.20 × 1,480 = 296 kWh/kWp/year, worth 296 × 0.80 = R$ 237/year. Payback = 900/237 = 3.8 years, before tracker maintenance and land differences.
3. Extra = 5 × (2,400 − 350) = R$ 10,250. Justification must come from the covered parking/patio value, roof unsuitability, or shading/orientation gains — not energy alone.
4. Module area = 15/0.21 = 71.4 m². Land = 71.4/0.45 = 159 m².
5. Gain during those hours = 3 × 0.40% = 1.2%; annual ≈ 0.70 × 1.2% = 0.84%.
6. Galvanic corrosion: dissimilar metals plus salt moisture form a cell, corroding the less noble metal and loosening fixings over years. Response: compatible materials (stainless fasteners), isolating washers/pads, and manufacturer-specified combinations for coastal exposure.

## Essay prompts

1. Compare flush roof, tilted flat-roof and ground mounting on energy, structure, cost, maintenance and land/roof use, with numbers for a 6 kWp system.
2. "The cheapest mounting is the best mounting." Test this claim over a 25-year life, including corrosion, ventilation, shading and removal-for-repair costs.
