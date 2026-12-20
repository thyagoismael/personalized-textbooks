# Practical Project — PHYS-087 Mapping the Valley of Stability from Mass Data

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small chart of nuclides from published mass data (or the sample data below), compute binding energies and beta-decay Q values, and see the valley of stability, pairing zigzag, and magic-number effects emerge from numbers you calculated yourself. Simulation and data analysis only: no radioactive sources, no radiation detectors, nothing to buy.

## Physics used

Binding energy B = [Z m(¹H) + N m_n − m(atom)]c² with 1 u = 931.49 MeV/c². Beta-minus Q = [m(atom, Z) − m(atom, Z+1)]c² at fixed A. Semi-empirical mass formula with a_v = 15.8, a_s = 18.3, a_c = 0.714, a_a = 23.2 MeV, pairing δ = 12/A^(1/2) MeV. Valley floor Z ≈ A/(2 + 0.0154A^(2/3)).

## Materials

Computer or phone with Python or a spreadsheet, battery powered; notebook. Sample atomic masses in u: H-2 2.014102, He-4 4.002603, C-12 12.000000, C-14 14.003242, N-14 14.003074, O-16 15.994915, Ca-40 39.962591, Fe-56 55.934937, Ni-62 61.928345, Sn-120 119.902199, Pb-208 207.976652, U-238 238.050788. Constants: m(¹H) = 1.007825 u, m_n = 1.008665 u.

## Estimated cost and time

No cost; 1–2 hours.

## Safety limits

None beyond ordinary screen use. This project uses published data only; do not seek out radioactive materials for it.

## Procedure

1. Enter the sample masses in a table with Z, N, A for each nuclide. Compute B and B/A for each. Plot B/A against A and mark the iron–nickel peak region.
2. For each nuclide, compute the semi-empirical mass formula prediction and the residual (measured B minus predicted B). Note which nuclides have large positive residuals and check them against magic numbers.
3. For A = 14, compute the beta-minus Q value from C-14 to N-14. Confirm it is positive and small, and relate its size to the long half-life.
4. Using the valley formula, tabulate predicted stable Z for A = 16, 40, 56, 90, 120, 150, 208, 238. Compare with the stable or near-stable nuclides in your table.
5. Draw a miniature chart: N horizontal, Z vertical, plot your twelve nuclides, sketch the valley band through them, and mark magic rows/columns at 2, 8, 20, 28, 50, 82, 126 where they fall in range.
6. Optional extension: download a public atomic mass table (for example the Atomic Mass Evaluation data file) and repeat steps 1–2 for all nuclides, plotting residuals over the full chart.

## Observe and record

Shape of the B/A curve; which nuclides the drop model underbinds; sign and size of the C-14 Q value; agreement of valley predictions; where your points sit relative to magic lines.

## Expected results

B/A rises from about 1.1 MeV (H-2) through 7.07 (He-4) and 7.68 (C-12) to about 8.79–8.80 near Fe-56/Ni-62, then falls to 7.87 (Pb-208) and 7.57 (U-238). Residuals are largest and positive for doubly magic He-4, O-16, Ca-40, Pb-208. C-14 Q ≈ 0.156 MeV. Valley predictions land within about one unit of Z of the actual stable isobars.

## Troubleshooting

B/A above 9 MeV or negative: check Z and N assignments and that atomic (not nuclear) masses are used with hydrogen-atom masses. Residuals huge for light nuclei: expected — the drop model fails for very small A; note it rather than fixing it. Spreadsheet cube roots: use A^(1/3) with fractional exponent, not integer division.

## Harder variation

Add the A = 64 isobars Ni-64, Cu-64, Zn-64 (masses 63.927966, 63.929765, 63.929142 u) and plot atomic mass against Z to see the two pairing parabolas. Then find, from a full mass table, the neutron separation energy along the tin isotopes and locate the drop after N = 82.
