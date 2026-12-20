# Practical Project — PHYS-086 Mapping Fields and Testing Magnetic Materials

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Map the field of a small permanent magnet, test how materials respond to it, and measure the inverse-cube fall-off of a dipole field. No cryogenics are required or permitted in this project: superconductivity is studied here only through the field patterns it shares with ordinary magnets, not by cooling anything.

## Physics used

Dipole field on axis B ≈ (μ_0/4π)(2m/r^3); magnetization M = χH with χ negative for diamagnets and positive for paramagnets; ferromagnetic materials are strongly attracted and can retain magnetization (hysteresis), while soft iron loses it when the magnet is removed. Magnetic pressure scale B^2/(2μ_0) sets the force between magnet and steel plate.

## Materials

One small permanent magnet (a refrigerator or craft magnet is enough); a compass or a phone magnetometer application; a ruler; paper clips or small steel screws; samples of aluminium foil, copper wire or coin, wood, plastic, and a steel nail or screw; notebook. Battery-powered devices only, such as a phone; no mains electricity, no coils connected to any power source.

## Estimated cost and time

Essentially zero cost using household items; 1–2 hours.

## Safety limits

Use only a small magnet you can comfortably pull apart from a steel surface with your fingers. Strong neodymium magnets can pinch skin severely, shatter when they snap together, damage phones, cards, and mechanical watches, and are dangerous if swallowed, especially by children; keep them away from children, pacemakers and other medical implants, and magnetic storage media, and store them separated by a spacer. Do not use liquid nitrogen or any cryogen for this project, and do not attempt to cool a superconductor. Keep the magnet away from eyes when separating it from steel, and stop if anything cracks or chips.

## Procedure

1. Place the magnet on paper and use the compass at grid points around it to sketch field direction; mark where the compass deflection reverses.
2. Along the magnet axis, record compass deflection or phone magnetometer readings at distances from 2 cm to 20 cm. Plot reading against distance on log-log axes and check for a slope near −3 at distances large compared with the magnet size.
3. Test each sample material for attraction: ferromagnetic (strong), weakly attracted, or no detectable response. Record which are which and connect the result to the sign and size of χ.
4. Magnetize the steel nail by stroking it repeatedly in one direction with the magnet. Test how many paper clips it lifts, then drop it several times or tap it sharply and retest. Repeat with a soft iron object if available and compare how well each retains magnetization.
5. Measure the pull-off force roughly by hanging paper clips or known small masses from the magnet against a steel plate until it detaches, and compare with the pressure estimate B^2/(2μ_0) using a surface field guess of 0.1 to 0.4 T and the contact area.

## Observe and record

Field-line sketch; distance readings and log-log slope; material classification table; paper-clip counts before and after tapping; pull-off mass and the pressure estimate.

## Expected results

Field direction reverses across the magnet's midplane; far-field readings fall roughly as 1/r^3; steel is strongly attracted, aluminium and copper show no visible response at this sensitivity despite their nonzero χ; the stroked nail retains some magnetization that tapping partially destroys, illustrating domains and hysteresis.

## Troubleshooting

Compass readings erratic near steel furniture: move to a wooden table away from appliances. Phone magnetometer saturates near the magnet: start farther away and subtract the background Earth-field reading. Nail will not magnetize: stroke in one direction only, lifting the magnet clear at the end of each stroke.

## Harder variation

Estimate the magnet's dipole moment m from your far-field data using B = (μ_0/4π)(2m/r^3), then predict the field at a distance you did not measure and test the prediction. Compare two magnets of different sizes and relate the moment ratio to their volumes and material grades.
