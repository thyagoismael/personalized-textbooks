# Appendix — Semiconductors and Devices in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Intrinsic carriers as a design floor

Intrinsic density sets leakage floors everywhere. Silicon's n_i ≈ 10^{10} cm^{-3} at 300 K, doubling roughly every 8–10 K, is why standby leakage climbs steeply in hot chips and why germanium (n_i ≈ 2.4 × 10^{13} cm^{-3}) lost to silicon despite higher mobility. Wide-bandgap SiC and GaN push intrinsic behaviour to temperatures silicon cannot survive, enabling power electronics near engines and in high-voltage converters.

## A.2 Doping as manufacturing

Ion implantation doses are specified in ions/cm², from 10^{11} for threshold adjustment to above 10^{15} for source/drain regions, at energies from under 1 keV to MeV. A single chip may receive dozens of implant steps through different masks. Resistivity specifications on wafers, from milliohms·cm to kilohms·cm, are doping specifications in disguise, converted through mobility curves.

## A.3 Transport and lifetime engineering

Solar-cell production is lifetime management: passivation layers keep surface recombination low so minority carriers survive the roughly 170 μm wafer thickness, and production cell efficiencies above 24 percent rest on diffusion lengths several times that thickness. Fast-recovery diodes do the opposite, introducing recombination centres deliberately to cut stored charge and switching loss in power supplies.

## A.4 Junctions that hold voltage

Power diodes and transistors block voltage across lightly doped drift regions: a 1200 V silicon device needs a drift layer of order 100 μm; SiC, with roughly ten times the critical field, needs about a tenth of that and switches faster with lower loss. Varactor diodes turn depletion capacitance into voltage-tuned capacitors for oscillators; abrupt junctions tune roughly as 1/√V, hyperabrupt profiles faster.

## A.5 Diodes in systems

Rectifier bridges, freewheeling diodes in motor drives, and Schottky diodes in switching converters handle amperes to kiloamperes. LEDs have displaced incandescent lighting by converting well over half of input power to light in favourable colours, versus a few percent for filaments. Photodiodes plus transimpedance amplifiers terminate optical-fibre links; solar modules string about 60–72 cells in series for roughly 35–45 V open-circuit per panel.

## A.6 Bipolar devices where they remain

Silicon–germanium HBTs with transition frequencies above 300 GHz serve radar, optical-network, and wireless front ends. Precision analogue design still uses BJT input stages for low noise and high g_m per milliampere, and bandgap references built from ΔV_{BE} hold about 1.25 V stable to parts per million per kelvin. IGBTs, MOS-gated bipolar switches, control traction motors and industrial drives at hundreds of amperes and kilovolts.

## A.7 MOSFETs from logic to power

One device family spans femtofarad logic gates switching in picoseconds and power MOSFETs with milliohm on-resistance switching hundreds of amperes. Gate drivers must deliver gate charge — tens to hundreds of nanocoulombs for power devices — in nanoseconds, so driver design is current design. In logic, billions of gates share a power budget set by P = αCV²f plus leakage; voltage–frequency scaling is the everyday compromise.

## A.8 Integration and its frontiers

Leading chips combine tens of billions of transistors, gigabytes of stacked memory nearby, and dozens of metal layers, fabricated in plants costing tens of billions of dollars. Chiplets, three-dimensional stacking, and silicon photonics extend integration when monolithic scaling stalls. Compound semiconductors fill the gaps silicon physics leaves: GaN for efficient power and radio-frequency amplification, InP and GaAs for lasers and low-noise receivers, perovskites and organics for cheap large-area light harvesting and displays.

## Closing note

The through-line of this sprint is control: of carrier density by doping, of carrier flow by barriers and fields, of charge storage by geometry. Integrated circuits industrialized that control until a single package holds more switches than a city holds people — each one still obeying the junction and channel physics of these eight topics.
