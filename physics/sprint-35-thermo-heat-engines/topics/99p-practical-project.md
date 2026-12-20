# Practical Project — PHYS-035 A Tin-Can Stirling Engine and Your Fridge's COP

This project is optional interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Build a low-temperature Stirling engine that runs on hot water and room air, and separately estimate how well your refrigerator performs against its Carnot limit.

## Physics used

A heat engine takes heat from a hot reservoir, rejects part to a cold reservoir, and converts the difference to work; efficiency cannot exceed the Carnot value 1 − T_c/T_h. A Stirling engine cycles a fixed amount of gas through expansion, cooling, compression, and heating, driven here by a displacer moving air between hot and cold ends. A refrigerator reverses the flow, with coefficient of performance COP = Q_c/W, bounded by T_c/(T_h − T_c).

## Materials

- Two tin cans of different sizes, or one can plus a balloon membrane; scissors and a nail for holes
- Steel wool or a foam plug as displacer, thin wire, a small bead or bottle cap as flywheel
- Basin of hot water, ice or cold water for the cold side, thermometer
- Tape, glue, a CD or light plastic disc as flywheel if available (R$0–20 total)
- For the fridge audit: thermometer, notebook, and the fridge's rated power from its label if visible

## Estimated cost and time

R$0–20 from cans and household scraps. About 2–3 hours for the engine, which is fiddly, plus 30 minutes for the fridge audit.

## Safety limits

Hot water at most about 70 °C in an open basin; scalds are the main risk, so use mitts and keep the basin stable. Never seal a heated container: the engine must breathe through its moving membrane, and no capped bottle or can goes into hot water, because trapped air and steam can burst it. Cut tin edges are sharp; fold or tape every edge and wear gloves while cutting. No live mains, no flames; hot water is the heat source.

## Steps

1. Build the engine: fit the displacer loosely inside the large can so it can move up and down, connect it by wire through the sealed top to a crank on the flywheel axle, and close the top with a balloon membrane linked to the same crank about a quarter-turn out of phase with the displacer.
2. Test by hand: spin the flywheel and confirm the displacer and membrane move smoothly without rubbing or leaking badly.
3. Set the can bottom in hot water near 65 °C with the top in room air, give the flywheel a gentle spin in the correct direction, and wait. Count revolutions per minute once it sustains itself.
4. Vary the temperature gap: cooler water, then ice on top, and record speed and whether it still runs. Find the smallest gap that sustains motion.
5. Fridge audit: measure inside temperature and room temperature, note how often the compressor runs in an hour by listening, and read rated power from the label if accessible without moving the fridge.
6. Compute the Carnot COP between the measured temperatures and estimate the real COP from typical figures or from cooling a known mass of water, timing how fast a bottle of water chills.

## What to observe and record

Record hot and cold temperatures, engine speed, starting direction, and the minimum gap for sustained running. For the fridge, record temperatures, duty cycle, and rated power.

## Expected results

With the bottom at 65 °C (338 K) and top near 32 °C (305 K), the Carnot ceiling is 1 − 305/338 ≈ 10%, and a homemade engine converts well under 1% to shaft work, yet that suffices to spin a light flywheel at roughly 60–300 rpm if friction is low. It may need a gap of 20–40 °C to keep running. A fridge at 4 °C (277 K) in a 32 °C room (305 K) has Carnot COP = 277/(305 − 277) ≈ 9.9; real household fridges achieve COP around 1.5–3, so each joule of electricity moves roughly 2 joules of heat. Chilling 1 litre of water from 32 °C to 5 °C removes about 113 kJ of heat.

## Troubleshooting

If the engine will not sustain, the usual culprits are friction, air leaks, wrong phase between displacer and membrane, and a flywheel too heavy or unbalanced; fix one at a time and retest by hand-spinning. If it runs backward, flip the starting spin. If the membrane sags, use a fresher balloon. If fridge temperatures swing, measure after the door has stayed closed for an hour and average two readings.

## Harder variation

Add a tiny load, such as lifting a paperclip on a thread wound on the axle, and estimate shaft power from mgh per time, then efficiency against heat drawn from the water's cooling. Or compare cooling strategies for a room: fan, evaporative cloth, and air conditioning, estimating COP or its absence for each and what that means for the electricity bill.
