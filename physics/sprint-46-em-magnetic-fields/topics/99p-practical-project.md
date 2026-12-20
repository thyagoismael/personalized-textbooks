# Practical Project — PHYS-046 Build a Simple DC Motor

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Build a DC motor from copper wire, paper clips, a battery, and a magnet, then vary voltage and magnet distance and measure how speed responds. This is the principle inside every fan, drill, and pump motor: a current loop in a magnetic field feels a torque, and a commutator keeps it turning the same way.

## Physics used

A wire carrying current I in field B feels F = I L B sin θ. On opposite sides of a loop these forces form a couple: torque τ = N I A B sin φ, with N turns, area A, and magnetic moment μ = N I A. Unswitched, torque reverses each half turn and the coil only oscillates. Scraping enamel from only half of one axle end makes a crude commutator: current flows only during the useful half turn, and inertia carries the coil through the rest.

## Materials

- Enamelled copper wire, about 0.5 mm, 2 m (scavenged from a dead motor or transformer at the shop, or R$ 5–10)
- AA or D cell, 1.5 V, plus holder or tape (R$ 3–6)
- Two large paper clips, cardboard or wood base, tape, pliers, sandpaper
- Strong ferrite or neodymium magnet; a dead speaker magnet is ideal and free
- Optional: cheap multimeter, phone slow-motion camera

## Estimated cost and time

R$ 0–15 with scavenged parts. About 45–75 minutes, including the first coil that refuses to spin.

## Safety limits

Low-voltage battery only, 1.5–3 V maximum, absolutely no live mains. The coil is nearly a short circuit, so coil and battery warm up: run bursts under 30 seconds and disconnect if anything is hot to touch. Strong magnets pinch skin and snap together hard enough to chip; keep fingers out of the closing gap and magnets away from bank cards.

## Steps

1. Wind 8–12 turns around a marker pen to make a coil about 3 cm across, leaving 3 cm tails on opposite sides along one axis. Wrap each tail twice around the coil to hold its shape.
2. Scrape enamel all around one tail. On the other tail scrape only the top half — this is the commutator, so note which side is bare.
3. Bend each paper clip into a support with a small top loop. Fix them to the base about 4 cm apart so the tails rest in the loops and spin freely.
4. Connect one clip to each battery terminal. Place the magnet under the coil, as close as possible without touching.
5. Flick the coil gently. Reverse the battery, then flip the magnet, and confirm spin direction reverses each time.
6. Estimate revolutions per second by slow-motion video or counting a marked turn. Repeat with two cells in series (3 V), then with the magnet 1 cm farther away.
7. If you have a multimeter, briefly measure current in series.

## What to observe and record

Record turns, coil diameter, voltage, current, magnet distance, spin direction for each polarity, and speed for each configuration. Note whether it self-starts from any angle or only some, and how warm things get after 10, 20, and 30 seconds.

## Expected results

A 10-turn, 3 cm coil has A ≈ 7 × 10⁻⁴ m². With I ≈ 0.5–1.5 A and B ≈ 0.05–0.2 T from a speaker magnet, peak torque τ = N I A B is roughly 0.4–2 × 10⁻³ N·m — tiny, but the coil weighs almost nothing. Expect 5–30 revolutions per second on 1.5 V, faster on 3 V, and a clear drop when the magnet moves away, since B falls steeply with distance. Reversing current or field reverses rotation; reversing both restores it. Current near or above 1 A from an AA cell is normal here and explains the heating: most input power becomes I²R heat, so efficiency is a few percent.

## Troubleshooting

No spin: enamel not fully scraped, poor contact in the clip loops, or the half-scraped tail bare on the wrong side so current flows during the braking half turn — rotate that tail 180 degrees. Oscillates but will not rotate: commutator timing off or friction too high; rebalance the coil. Spins then fades: battery sagging under heavy current; rest it or use a D cell. Coil hits the magnet: tails not on one axis; straighten them against a ruler.

## Harder variation

Build a proper split-ring commutator from a cork and two copper foil strips so current flows on both half turns, and compare speed and current with the half-scraped version at the same voltage. Then wind a coil with twice the turns of thinner wire and test starting torque — largest load lifted on a thread wound round the axle — against τ = N I A B, watching whether extra resistance reducing I cancels the extra turns.
