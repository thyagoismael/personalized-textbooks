# Topic 3 — Wind Loads and Uplift

Wind is the load that tears arrays off roofs. Moving air exerts pressure proportional to the square of its speed, and flow over a tilted module or a roof edge creates suction — uplift — that can exceed the array's weight several times over. Mounting design is therefore mostly wind design: estimating pressure, applying shape and exposure factors from the applicable standard, and providing fixings and structure with verified resistance. This topic teaches magnitudes and mechanisms; site-specific wind design follows the current standard for the location and is professional work.

The starting point is dynamic pressure: q = (1/2) × rho × v², with air density rho ≈ 1.225 kg/m³. At v = 20 m/s (72 km/h), q = 0.5 × 1.225 × 400 = 245 Pa. At 30 m/s (108 km/h), q = 551 Pa. At 40 m/s (144 km/h), q = 980 Pa. At 50 m/s, q = 1,531 Pa. The square law is the lesson: doubling wind speed quadruples pressure. Design wind speeds are not everyday winds; standards define a basic wind speed for the region (a rare gust with a stated return period), then modify it for terrain exposure, height, topography and building importance. A sheltered inland site and an exposed coastal or hilltop site can differ by a factor of two in pressure for the same storm.

Pressure on a module is q multiplied by a pressure coefficient that depends on tilt, position and wind direction. Flow separating over a roof edge or over the top edge of a tilted row produces strong local suction; coefficients of −1.0 to −2.0 (suction of one to two times q) occur at edges and corners, with lower values in the interior of a large array. Take q = 700 Pa and coefficient −1.5 at an edge zone: uplift pressure = 1,050 Pa, against dead load pressure of about 135 Pa (Topic 2). Net uplift ≈ 915 Pa, roughly seven times the weight. Per module of 2.6 m², net uplift force = 915 × 2.6 = 2,379 N, equivalent to about 243 kg trying to lift a 28 kg module. Clamps, rails, feet and their fixings into structure must resist that, repeatedly, in gusts, for decades, without loosening. This is why fixing quality and pull-out resistance govern, and why arrays occasionally fail in storms that leave the roof covering intact: the array added a sail the roof never had.

Tilt and geometry change exposure. Flush-mounted arrays on pitched roofs experience pressures related to the roof zones — highest suction near eaves, ridges and corners — and keeping arrays back from edges reduces the worst coefficients. Tilted rows on flat roofs and ground mounts present a wing-like surface; wind from behind lifts the row, wind from the front pushes it down and back, and the end rows and row ends see the highest loads. Ground-mount posts must resist overturning moment: uplift force times its lever arm about the post base, plus horizontal drag. A row 10 m long and 2.2 m wide (22 m²) at net uplift 600 Pa experiences 13.2 kN of lift; shared by 4 posts, 3.3 kN pull-out per post, which footing size, depth and soil type must resist with margin. Screw piles, driven posts and concrete footings are different answers to the same pull-out arithmetic, chosen by soil and verified by test or calculation.

Fatigue and loosening are the slow version of the same problem. Gusts cycle fixings thousands of times; inadequately torqued bolts, clamps on module frames outside their specified zones, and rails spanning too far between feet all degrade. Module manufacturers specify clamp positions and maximum loads (often rated, for example, 2,400 Pa downward and 1,600 Pa upward for standard modules, higher for reinforced types); exceeding the module's own load rating breaks glass or frames even if the mount survives. The design checks three resistances in series: module load rating, clamp/rail capacity, and fixing pull-out from the structure. The weakest governs, and all three must exceed the factored wind load.

Exposure decisions by the owner matter too. Removing a sheltering tree line, building on a hill crest, or choosing a high tilt for marginal energy gain all raise wind load. Conversely, a lower tilt on a flat roof — 10° instead of 20° — can cut uplift coefficients substantially while losing only a few percent of annual energy and reducing row spacing needs. Wind, energy and area are one optimisation, not three separate ones (Topics 4–5).

Finally, storm behaviour: modules are not sails to be furled, and no one should be on a roof adjusting anything as weather arrives. The design either resists the standard's wind load or it does not; inspection after severe storms — from the ground, looking for displaced modules, bent rails or debris — is the owner's role, with repair by qualified professionals.

Wind direction and array position interact in ways a single coefficient hides. Suction peaks when flow separates at edges, so the same module experiences different loads as wind veers; design envelopes take the worst direction for each zone. Arrays near roof edges, parapets and changes of roof level sit in separated-flow regions with amplified turbulence. Ground rows shelter each other for some directions and funnel flow for others, loading end rows hardest. Computational fluid dynamics and wind-tunnel testing inform manufacturer design tables for specific systems, which is why proprietary mounting systems come with span and fixing tables tied to wind zones and building geometry. Using those tables within their stated limits is engineering; extrapolating them to taller buildings, steeper tilts or more exposed terrain than they cover is not. The magnitudes in this topic tell the owner what questions to ask; the tables and standards give the site-specific answers.

> **Misconception:** "The array is heavy, so wind cannot move it." Weight resists uplift at about 135 Pa; storm suction reaches 1,000 Pa or more at edges. Gravity contributes barely a tenth of the needed resistance. What holds an array down is fixing pull-out strength and structural load path, verified against a design wind pressure that grows with the square of wind speed.

## Worked examples

**Example 1 — Pressure from speed.** Design gust 38 m/s: q = 0.5 × 1.225 × 38² = 0.6125 × 1,444 = 884 Pa. Edge coefficient −1.4 gives suction 1,238 Pa. Net of dead load 135 Pa: 1,103 Pa uplift. Per 2.6 m² module: 2,868 N. If four clamps share it, each clamp/rail path carries about 717 N in this gust — the number fixings are checked against, with safety factors from the standard.

**Example 2 — Ground row overturning.** Row area 22 m², net uplift pressure 550 Pa, lift = 12.1 kN acting at 1.0 m horizontal offset from post line (simplified). Overturning moment ≈ 12.1 kN·m. Four posts with footings resisting pull-out: each must provide about 12.1/4 = 3.0 kN of pull-out resistance plus its share of direct lift already counted — order 3–4 kN per post. A small concrete block of 0.3 m³ masses about 720 kg (7.1 kN weight), adequate in this simplified check; soil friction and embedment add more, as verified professionally.

**Example 3 — Tilt trade.** Reducing flat-roof tilt from 25° to 12° might cut peak uplift coefficient from −1.6 to −1.1 (illustrative), a 31% load reduction, while annual energy falls perhaps 3–5% at mid-latitudes and row spacing shrinks, allowing more modules. On a wind-exposed, area-limited roof the lower tilt can deliver more total energy with less structure.

## Exercises

1. Compute q at 25, 35 and 45 m/s. Ratio of pressures 45 versus 25 m/s?
2. q = 800 Pa, edge coefficient −1.8, dead load 140 Pa, module area 2.6 m². Net uplift pressure and force per module. Equivalent lifted mass?
3. A module is load-rated 1,600 Pa upward. Design suction at its position is 1,350 Pa before safety factors. Margin? If a corner position has coefficient 1.4 times the interior value, what suction results and what design responses exist?
4. Ground row 30 m², net uplift 500 Pa, 6 posts. Lift per post in kN and equivalent kg.
5. Wind speed estimate is 10% too low. By what percentage is pressure underestimated? Why does this justify standard safety factors?
6. Flush array near a roof corner versus moved 1 m inward: coefficients −2.0 versus −1.2 at q = 750 Pa. Suction pressures and percentage reduction.

## Solutions

1. q = 0.6125 v². 25 m/s: 383 Pa. 35 m/s: 751 Pa. 45 m/s: 1,240 Pa. Ratio = (45/25)² = 3.24.
2. Suction = 1,440 Pa; net uplift = 1,300 Pa; force = 1,300 × 2.6 = 3,380 N, equivalent to 3,380/9.81 = 345 kg.
3. Margin = 1,600/1,350 = 1.19 before factors — thin. Corner suction = 1,350 × 1.4 = 1,890 Pa, above rating. Responses: keep modules out of corner zones, use higher-rated modules, add fixings/clamps as manufacturer allows, lower tilt, or redesign layout — verified against the standard.
4. Total lift = 30 × 500 = 15,000 N = 15 kN; per post 2.5 kN, equivalent to about 255 kg pull-out.
5. Pressure scales with v²: 1.1² = 1.21, so 21% underestimated. Small speed errors and gust variability justify factored design loads rather than bare estimates.
6. Corner: 1,500 Pa. Inward: 900 Pa. Reduction = 40%. Setbacks from edges are cheap wind resistance.

## Essay prompts

1. Derive wind uplift on an edge module from dynamic pressure and coefficients, compare with dead load, and explain what actually holds the array down. Include fatigue and module load ratings.
2. Tilt, wind load, row spacing and energy form one optimisation. Develop this for a flat roof in a windy coastal location versus a sheltered inland one.
