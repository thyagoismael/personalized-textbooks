# Topic 2 — Dead Loads and Roof Loading

Dead load is the permanent weight of the array and its mounting, acting downward. It is the easiest load to compute and the one most often waved away with "solar panels are light". They are light per square metre; the engineering question is whether the specific roof structure — rafters, purlins, battens, slab, and their connections and condition — carries the added load with adequate margin, concentrated at fixing points rather than spread evenly, for decades, including when the roof is also carrying wind, rain and a maintenance worker.

Start with module mass. A 550 Wp module of about 2.6 m² typically masses 27–30 kg; take 28 kg. That is 28/2.6 = 10.8 kg/m². Rails, clamps and fixings add roughly 2–4 kg/m² of module area; take 3 kg/m². Total dead load ≈ 13.8 kg/m² of module area, a pressure of 13.8 × 9.81 = 135 Pa (0.135 kN/m²). A 6-module, 3.3 kWp array masses about 6 × 28 + mounting 47 = 215 kg spread over 15.6 m². As a distributed load that is modest — comparable to a person standing on each square metre being far heavier locally. Roofs are generally designed for imposed loads of order 0.5–1.0 kN/m² or more depending on type and standard, so a sound roof usually accepts flush-mounted PV dead load comfortably. "Usually" and "sound" carry the whole argument.

Three qualifications turn the easy calculation into engineering. First, concentration: load reaches the roof through fixing feet, perhaps one foot per 1–2 m², each carrying 15–30 kg of dead load plus wind uplift (Topic 3) into a rafter or purlin. A foot fixed only into a tile, batten or thin sheet, missing the structural member, concentrates load where there is no strength and creates a leak path. Fixing into structure, with flashing or sealing appropriate to the roof covering, is the difference between a mount and a hope. Second, condition: rotten timber, corroded steel, cracked tiles, deteriorated slab reinforcement or termite damage can halve a roof's capacity. The array will also outlast a roof covering near end of life; installing 25-year modules on a covering with 5 years left guarantees an expensive removal and refit. Roof assessment (Topic 6) precedes mounting design, not follows it. Third, load path: added weight must travel through rafters to walls to foundations. Long-span, lightly built structures — some metal sheds, pergolas, carports not designed for it — may govern even when the covering looks fine. Where capacity is doubtful, a structural engineer assesses; that assessment is cheap relative to a roof failure.

Flat roofs add ponding interaction: tilted frames and ballast (Topic 1) must not block drainage, and added load plus ponded water — 100 mm of water is 100 kg/m², seven times the array dead load — can exceed slab capacity where drains block. Ballasted systems, which resist wind uplift by weight rather than fixings, deliberately add load: ballast of 10–25 kg/m² of roof area is common, doubling or tripling total dead load, and is only viable where the slab is verified for it. The trade is no roof penetrations versus structural demand; neither side is free.

Ground mounting moves dead load into footings. A row of modules 10 m long, 2.2 m sloped width, masses about 22 m² × 13.8 kg/m² = 304 kg plus structure, carried by perhaps 4 posts: about 90 kg per post downward, trivial for soil bearing. Ground-mount foundations are governed not by dead load but by wind uplift and overturning (Topic 3), which try to pull posts out and tip rows over. Similarly, roof fixings are governed by uplift, not weight. Dead load is the load that is always there; wind is the load that sizes the connections.

Snow load, significant in cold climates, adds to dead load and can slide off tilted modules in sheets. In most of Brazil snow is not a design case, but the general method stands: the applicable standard for the location defines load combinations — dead plus wind, dead plus imposed, and so on — and the designer checks the governing combination rather than each load in isolation. This course teaches the magnitudes and reasoning; applying a specific standard to a specific roof is professional work with the current text in hand.

A final practical point: maintenance load. Someone will eventually walk or kneel on that roof to clean modules, replace a connector or repair a tile. Access paths, walk boards and keeping fixings out of fragile covering areas are part of load design. An array covering every square metre of a fragile roof with no access plan converts every future repair into a module-removal exercise, with breakage risk to modules and covering alike.

Load combinations deserve one more layer of explanation, because dead load never acts alone. Standards define combinations such as dead plus wind uplift, dead plus imposed maintenance load, and dead plus ponding where drainage can fail, each with partial safety factors reflecting uncertainty. The array changes several terms at once: it adds dead load, adds wind area and uplift, obstructs drainage paths, and changes where maintenance loads can be applied. A roof that carried its original loads with modest margin may fail a combination check even though array dead load alone looks trivial. Conversely, a well-designed array on a sound roof passes combinations comfortably, which is the common case. The professional assessment is precisely this combination check against the specific structure and current standard. Owners should expect the question to be asked and answered in documents, not waved away with the observation that panels are light.

> **Misconception:** "Panels weigh about 14 kg/m², roofs carry people, so any roof is fine." The distributed number is small; the failures come from concentration at fixings that miss structure, deteriorated members, end-of-life coverings, blocked drainage with ponding, and lightly built spans never designed for added load. Dead load is a necessary check, not a sufficient one, and condition assessment matters as much as arithmetic.

## Worked examples

**Example 1 — Array weight and pressure.** Ten 550 Wp modules, 28 kg each, area 2.6 m² each; mounting 3 kg/m². Module mass 280 kg; mounting 10 × 2.6 × 3 = 78 kg; total 358 kg over 26 m² = 13.8 kg/m² = 135 Pa. If fixings are one per module pair (5 feet rows... say 20 feet), each foot carries about 358/20 = 17.9 kg dead load, before wind.

**Example 2 — Ballasted flat roof.** Roof area allocated 50 m²; a 5.5 kWp array at 21% module efficiency covers 5.5/0.21 = 26.2 m². Take module plus frame dead load 14 kg/m² over 26 m² = 364 kg, ballast 15 kg/m² over the 50 m² footprint = 750 kg. Total added 1,114 kg, average 22.3 kg/m² over the footprint — the slab must be verified for this plus ponding and imposed loads, which is why ballast is an engineering decision, not a convenience.

**Example 3 — Ponding comparison.** Blocked drain, 80 mm water over 40 m²: mass = 0.08 × 40 × 1,000 = 3,200 kg, or 80 kg/m² — about six times the array's 13.8 kg/m². Drainage maintenance protects the structure more than any module choice.

## Exercises

1. Eight modules, 27 kg each, 2.55 m² each, mounting 2.5 kg/m². Total mass, kg/m², and pressure in Pa.
2. An array dead load is 14 kg/m². Express as kN/m². A roof's assessed spare capacity is 0.30 kN/m². Margin factor?
3. Ballast adds 18 kg/m² over a 60 m² footprint; array and frames add 400 kg. Total added mass and average kg/m². Why might this be rejected on a light steel deck roof?
4. Fixings: 24 feet carry a 420 kg array. Dead load per foot? If wind uplift per foot is 1.2 kN (Topic 3), compare magnitudes and state which governs fixing design.
5. A roof covering has 6 years of life left; modules 25 years. Removal and refit of the array is estimated at R$ 4,000. Compare installing now versus re-covering the roof first at R$ 9,000 (covering needed within 6 years regardless). Frame the decision; exact finance is not required.
6. Ground row: module area 44 m², dead load 14 kg/m², structure 180 kg, 6 posts. Downward load per post. Why are footings usually larger than this suggests?

## Solutions

1. Modules 216 kg; mounting 8 × 2.55 × 2.5 = 51 kg; total 267 kg over 20.4 m² = 13.1 kg/m²; pressure = 13.1 × 9.81 = 128 Pa.
2. 14 × 9.81 = 137 Pa = 0.137 kN/m². Margin = 0.30/0.137 = 2.2 times the array dead load — before other load combinations, which the assessor must include.
3. Ballast = 1,080 kg; total 1,480 kg; average 24.7 kg/m². A light steel deck may lack spare capacity for that plus ponding/imposed loads; penetrative fixings into structure or a lighter tilted design may be required, as assessed professionally.
4. Dead per foot = 17.5 kg = 0.17 kN. Uplift 1.2 kN is about 7 times larger and opposite in direction; uplift governs fixing pull-out design.
5. Installing now commits to R$ 4,000 removal/refit in about 6 years plus breakage risk, and the covering cost is still paid then. Re-covering first pays R$ 9,000 now instead of in 6 years (time value aside) and avoids removal. Unless cash constraints dominate, re-covering first is usually rational; the key is seeing the removal cost before installing.
6. Total mass = 44 × 14 + 180 = 796 kg; per post 133 kg downward. Footings are sized by wind uplift, overturning moment and soil pull-out resistance, not by this modest downward load.

## Essay prompts

1. Dead load arithmetic is easy; roof acceptance is not. Explain concentration at fixings, condition, load path, ponding and covering life, with numbers, and state when a structural engineer must assess.
2. Compare ballasted and penetrative flat-roof mounting: load, waterproofing, wind resistance, and the verification each demands.
