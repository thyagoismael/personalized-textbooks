# Practical Project — PHYS-006 Mapping a Flow Field in a Basin

This project is optional, for interest and embodiment only: a way to see divergence and curl as things water actually does. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Create a two-dimensional flow in a shallow basin, map the velocity field on a grid by tracking floating tracers, and estimate divergence and curl from your measurements. Set up a vortex, source and sink, and uniform stream, testing: curl concentrates at the core, sources have positive divergence, circulation matches enclosed curl. The artifact is a vector field map with numbers attached.

## Physics used

Vector fields F(x, y) drawn as arrows. Divergence as net outflow per unit area, estimated from Δu÷Δx + Δv÷Δy. Curl as local rotation, estimated from Δv÷Δx − Δu÷Δy and tested with a tiny floating paddle. Line integrals and circulation around a rectangular loop. Green's theorem and the two-dimensional divergence theorem linking boundary circulation and flux to interior curl and divergence.

## Materials

- Wide shallow basin or tray, 35–50 cm across, flat bottom, free from the kitchen.
- Water, a few litres.
- Tracers: tiny paper bits, ground black pepper, or small leaf fragments, R$ 0–3.
- Straw for blowing gentle currents; spoon or stick for stirring a vortex.
- Needle-free syringe or turkey baster to inject and withdraw water as source and sink; pharmacy syringe about R$ 2–4.
- Tape marks on the rim, graph paper, pencil, phone camera overhead. Optional food colouring, R$ 3–6.

## Estimated cost and time

Cost: R$ 0–12. Time: 30 minutes setting up, 1 hour creating and filming the flows, 1–1.5 hours extracting velocities and computing divergence and curl from the video,.

## Safety limits

Water moved by breath, spoon, and hand syringe only: no mains electricity near the basin, and no plug-in pump, fan, or hair dryer. Keep the phone dry and securely supported above the water, not balanced over it. Wipe spills so the floor is not slippery. Wash hands afterwards. The syringe must have no needle; dispose of any sharp in its package properly.

## Steps

1. Fill the basin 2–3 cm deep and let it settle still. Prepare a matching coordinate grid on paper, stations every 5 cm, and fix the phone overhead filming the whole surface.
2. Sprinkle tracers sparsely. Stir steadily in a circle, remove the spoon smoothly, and film the vortex for 20–30 seconds as it decays.
3. Let the water settle. Inject water slowly just below the surface at one point with the syringe, filming the source; then draw water out at a point to make a sink.
4. Make a roughly uniform flow by blowing steadily through the straw across the surface.
5. From the video, track a tracer near each station over a known time interval and compute velocity components. Draw the field: an arrow per station, direction and length scaled to speed.
6. Estimate divergence and curl at a few interior points from neighbouring stations using the difference formulas above.
7. Draw a rectangular loop on the map, sum tangential velocity × segment length around it for the circulation, and compare with average curl inside × loop area.

## What to observe and record

Videos, velocity table, and arrow map for each flow. How vortex tracers move fast near the core and slow far away, and whether a tiny paper cross rotates as it travels — fluid-element rotation is curl made visible. Where tracers accumulate (convergence, negative divergence, as at a sink or wall) or thin out. How long each pattern survives.

## Expected results

Vortex tangential speed may reach 10–20 cm/s near the core just after stirring, falling to 2–4 cm/s at 15 cm radius, roughly like 1÷r outside the core. Curl near the core should be clearly positive for counterclockwise stirring, magnitude of order 1–3 per second, while far from the core it hovers near zero even though water still orbits — orbiting is not local rotation. Divergence at the source should be positive, of order 0.2–0.5 per second nearby, and negative at the sink. Circulation versus curl × area agreeing within 30–50 percent is honest success for hand-tracked tracers.

## Troubleshooting

Tracers clumping at edges: surface tension dominates; use smaller tracers, skim the surface, start with fresh water. Everything drifting one way: basin or table tilted; shim it level and retest with still water. Vortex dying in seconds: water too shallow or stirring too turbulent; deepen to 3 cm and stir smoothly. Noisy velocities: track over longer intervals and average several tracers per station, .

## Harder variation

Put a cup or stone in a gentle stream and map the field bending around it, locating stagnation points where velocity vanishes and shear zones where curl concentrates along its sides. Then audit Green's theorem in Python against boundary velocities alone. Finally, inject coloured water and relate dyed-area growth to injected flow.
