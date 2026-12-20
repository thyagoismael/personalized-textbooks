# Topic 4 — The Fuel Cycle: Enrichment, Breeding, and Resources

Natural uranium contains only 0.72 percent of the fissile isotope ^{235}U; the rest is ^{238}U, which cannot sustain a thermal chain reaction but can be converted into fissile plutonium. The fuel cycle is the industrial system built around those two facts: mining and milling ore, converting and enriching uranium, fabricating fuel, burning it in reactors, and managing what remains. Its choices determine how much of the mined resource is actually used — under one percent in a once-through light-water cycle, potentially most of it with breeding — and how proliferation-resistant the whole system is.

## From ore to fuel

Uranium ore grades vary from a few percent in rich deposits to about 0.1 percent or less in typical hard-rock mines. Mining and milling produce uranium oxide concentrate, often called yellowcake, which is converted to uranium hexafluoride, UF_{6}, a compound that is a gas at modest temperatures and the working fluid of enrichment. The choice is no accident: fluorine has a single stable isotope, so UF_{6} molecules differ in mass only through the uranium isotope, maximising the tiny mass difference enrichment must exploit. After enrichment, UF_{6} is converted back to UO_{2} powder for pellet fabrication. A 1000 MW electric reactor requires roughly 200 tonnes of natural uranium feed per year, yielding about 25–30 tonnes of enriched fuel; the rest leaves enrichment as depleted uranium tails, mostly ^{238}U with about 0.2–0.3 percent residual ^{235}U.

## Enrichment: separating near-identical atoms

^{235}U and ^{238}U are chemically identical; only their 1.3 percent mass difference can be exploited. Modern plants use gas centrifuges: UF_{6} spins at peripheral speeds of several hundred metres per second, and the heavier ^{238}UF_{6} concentrates slightly toward the wall while the lighter ^{235}UF_{6} enriches near the axis. A single centrifuge achieves a small separation factor, so thousands are connected in cascades, stages in series to raise enrichment and in parallel for throughput. The effort is measured in separative work units (SWU). Producing one kilogram of 4.5 percent enriched uranium from natural feed with 0.25 percent tails requires roughly 6–7 SWU and about 9 kg of natural uranium feed. Centrifuge enrichment uses roughly 50 kWh per SWU, about fifty times less electricity than the older gaseous diffusion process — an energy saving that also, unfortunately, makes centrifuge plants smaller and easier to conceal, which is why they are a proliferation focus.

Enrichment level is a bright line in policy. Reactor fuel at 3–5 percent is low-enriched uranium; material above 20 percent is high-enriched, and weapons typically use above 90 percent. The same cascade that makes 5 percent can, reconfigured or with product recycled as feed, make 90 percent, and most of the separative work lies in the early stages: going from natural 0.72 percent to 5 percent accomplishes a large fraction of the total effort to reach weapons grade. Safeguards therefore monitor enrichment plants closely, verifying declared flows and product assays.

## Conversion and breeding

A neutron captured by ^{238}U starts a decay chain to fissile plutonium:

$$ ^{238}U + n → ^{239}U → ^{239}Np + β^{-} → ^{239}Pu + β^{-} $$

with half-lives of 23.5 minutes for ^{239}U and 2.36 days for ^{239}Np. Similarly, ^{232}Th captures a neutron and, through ^{233}Pa (half-life 27 days), becomes fissile ^{233}U. Fertile material — ^{238}U or ^{232}Th — is thus a potential fuel reserve roughly a hundred times larger than the fissile material initially present.

The conversion ratio is fissile atoms produced divided by fissile atoms consumed. Light-water reactors achieve about 0.6: they burn plutonium as they make it but remain net consumers of fissile material. A breeder exceeds 1.0, producing more fissile material than it consumes, by using a fast neutron spectrum where η for ^{239}Pu rises above 2.2, leaving neutrons to spare after sustaining the chain and covering losses. A fast breeder core is typically surrounded by a blanket of ^{238}U that captures leaking neutrons and converts them to plutonium. Doubling time — how long to breed enough surplus for another reactor — is of order 10–20 years in practical designs. With breeding, the energy extractable from mined uranium rises by a factor of roughly 50–100, turning uranium resources from a century-scale supply at current use into a millennia-scale one. The obstacles have been economic and political rather than physical: uranium has stayed cheap enough that breeders and reprocessing struggle to compete with once-through fuel, and separated plutonium raises proliferation concerns.

## Reprocessing and the back end

Spent fuel contains roughly 95 percent uranium (mostly ^{238}U, with about 1 percent residual ^{235}U), about 1 percent plutonium, and a few percent fission products and minor actinides, by mass. Reprocessing chemically separates uranium and plutonium from fission products, allowing recycle as mixed-oxide (MOX) fuel — plutonium oxide blended with uranium oxide — in thermal reactors, or as fast-reactor fuel. The remaining high-level waste, concentrated fission products and minor actinides, is vitrified into glass for disposal. Reprocessing reduces the volume and long-term heat of waste requiring geological disposal and recovers fissile value, but costs more than fresh fuel at prevailing uranium prices and creates separated plutonium streams that must be safeguarded. Countries have split: some reprocess, others store spent fuel intact for direct disposal. Both routes still require a geological repository; reprocessing changes the waste form and inventory, it does not abolish disposal.

## Resources and energy return

Identified uranium resources recoverable at moderate cost are of order 6 million tonnes, against current consumption near 65,000 tonnes per year — roughly a century at present rates, before counting undiscovered deposits, higher-cost ores, phosphates, and the roughly 4 billion tonnes dissolved in seawater at 3 parts per billion. The resource question is therefore economic, not absolute: once-through use of cheap ore lasts generations, and breeding or seawater extraction extends supply essentially indefinitely, at higher cost. Energy return is favourable: mining, enrichment, and construction consume a small fraction of lifetime output, with lifecycle carbon emissions for nuclear power of order 12 g CO_{2} per kWh, comparable to wind and far below fossil generation. The fuel cycle's real difficulties are waste stewardship over long times, proliferation control, and capital cost — not running out of atoms.

> **Misconception:** Enrichment creates ^{235}U, and depleted uranium is what is left when the energy is used up. Enrichment only sorts atoms: every ^{235}U nucleus in the product was in the feed, and the tails still contain most of the original mass as ^{238}U, which is fertile, not spent. In a breeder economy those tails are fuel, not waste. Likewise, spent fuel is not empty: it retains most of its potential energy in ^{238}U and plutonium, unused because the once-through cycle chooses not to recover it.

## Worked examples

**Example 1 — Feed and tails balance.** Produce 1 kg of 4.5 percent enriched uranium from natural feed (0.72 percent) with tails at 0.25 percent. Mass balance: feed F = product P + tails T, and ^{235}U balance: 0.0072F = 0.045P + 0.0025T. With P = 1, solving gives F ≈ 9.0 kg and T ≈ 8.0 kg. Check: feed ^{235}U = 0.0648 kg; product plus tails = 0.045 + 0.020 = 0.065 kg. Nine kilograms mined for one kilogram loaded is the arithmetic behind enrichment economics.

**Example 2 — Breeding gain.** A fast reactor consumes 1000 kg of fissile material per year with conversion ratio 1.20. How much surplus fissile material is bred, and roughly how long to accumulate a new core inventory of 3000 kg? Production is 1200 kg, surplus 200 kg per year. Accumulating 3000 kg takes 15 years, ignoring processing losses and out-of-core inventory. This doubling time sets how fast a breeder fleet can grow from its own surplus.

**Example 3 — Resource lifetime.** Identified resources are 6 × 10^{6} tonnes; consumption is 6.5 × 10^{4} tonnes per year. Lifetime at constant use: about 92 years. If breeding extracts 60 times more energy per tonne, the same resource supports the same power for roughly 5500 years. The calculation is crude — demand growth, price, and discovery all move — but it shows breeding changes the resource category, not just the margin.

## Exercises

1. Repeat Example 1 with tails at 0.10 percent: find feed needed per kilogram of 4.5 percent product. Why do operators not always choose very low tails?
2. A centrifuge plant delivers 100,000 SWU per year. At 6.5 SWU per kilogram of 4.5 percent product, how much fuel does it make annually, and roughly how many 1000 MW reactors does that supply at 25 tonnes per reactor-year?
3. Explain why fluorine is the ideal partner element for enrichment, and why chemical separation of uranium isotopes is impractical.
4. A thermal reactor has conversion ratio 0.6 and consumes 1000 kg fissile per year. How much plutonium does it produce, and what is its net fissile consumption? Why can it never breed, in terms of η?
5. Thorium-232 is fertile and abundant, yet thorium cycles are not commercially dominant. Give two technical reasons involving ^{233}Pa or ^{232}U contamination, and one economic reason.
6. Seawater contains about 4 × 10^{9} tonnes of uranium at 3 ppb. Estimate the volume of seawater that must be processed to obtain 65,000 tonnes, and comment on feasibility.

### Solutions

1. With tails 0.10 percent: 0.0072F = 0.045 + 0.001(F − 1), so 0.0062F = 0.044, F ≈ 7.1 kg. Lower tails save feed but cost more separative work; the optimum balances uranium price against SWU price.
2. Product = 100,000/6.5 ≈ 15,400 kg, about 15 tonnes per year — less than one large reactor's annual reload of roughly 25 tonnes. Enrichment plants are sized in millions of SWU per year to serve fleets.
3. Fluorine has one stable isotope, so UF_{6} mass differences come only from uranium, and UF_{6} is volatile at mild temperatures. Isotopes are chemically identical to high precision, so chemistry offers almost no separation handle; only mass-dependent physical processes work.
4. Production = 600 kg; net consumption = 400 kg per year. In a thermal spectrum η for the fuel mixture is below 2 after losses to moderator, structure, fission products, and leakage, so fewer than one neutron per absorption remains for conversion after sustaining the chain. Breeding needs η comfortably above 2, achieved by ^{239}Pu in a fast spectrum.
5. ^{233}Pa has a 27-day half-life and absorbs neutrons, so it should ideally be removed and allowed to decay outside the flux, complicating liquid-fuel designs; side reactions produce ^{232}U, whose decay chain emits hard gamma rays, making fuel handling difficult (though proliferation-resistant). Economically, uranium fuel is cheap and established, so thorium offers no decisive cost advantage.
6. At 3 × 10^{-9} mass fraction, obtaining 6.5 × 10^{4} tonnes requires processing 6.5 × 10^{4}/3 × 10^{-9} ≈ 2.2 × 10^{13} tonnes of seawater, about 22,000 km^{3} per year. Passive adsorbents in ocean currents have extracted uranium experimentally, but at costs well above mining; it is a backstop resource, not a current supply.

## Essay prompts

1. The once-through cycle uses under one percent of mined uranium's potential energy, yet dominates commercially. Analyse the economic, technical, and proliferation reasons, and what would have to change for breeding to become attractive.
2. Enrichment is both an industrial necessity and a proliferation risk. Explain the physics that makes centrifuges efficient, why most separative work is done by the time reactor grade is reached, and how safeguards respond.
