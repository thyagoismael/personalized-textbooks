# Topic 4 — AC Coupling versus DC Coupling

Coupling describes where photovoltaic array, battery, and loads meet: on a DC bus or on the AC bus. DC-coupled systems connect array through a charge controller or hybrid inverter DC input to the battery; AC-coupled systems use a grid-tie inverter for the array and a separate battery inverter on the AC side. Each conversion stage costs efficiency, but architecture choice is driven by retrofit constraints, backup behaviour, scalability, and where energy mostly flows. Counting conversions for each energy path makes the comparison quantitative.

## DC coupling paths

In a DC-coupled hybrid, array energy charging the battery passes through one DC-DC conversion (MPPT charge control), then battery to AC load through the inverter: two conversions for stored energy, one (inverter) for direct daytime load if the hybrid inverter draws from the DC bus. Charging efficiency is high, and the array can charge the battery during a grid outage because the charge controller does not need grid reference. DC coupling suits new installations designed around one hybrid inverter, off-grid systems, and cases where most surplus is stored. Constraints: array voltage and current must match hybrid inverter MPPT inputs; expanding array or battery later is bounded by that unit's ratings; a single inverter failure disables both generation and backup.

## AC coupling paths

In AC coupling, array energy serves AC loads through the grid-tie inverter (one conversion), surplus charges the battery through the battery inverter's charger (second conversion), and discharge to load passes the battery inverter again. Stored-energy path therefore has three conversions, each losing a few percent. Advantages: retrofit to existing grid-tie systems without replacing the inverter, independent scaling of array and battery inverters, and battery inverter can be placed for backup panel convenience. During outage, the battery inverter forms a local grid and the grid-tie inverter may continue operating on it, controlled by frequency shifting or communications to curtail when batteries fill — an elegant but coordination-dependent behaviour that must be manufacturer-supported, not improvised.

## Efficiency accounting by path

Compare paths, not nameplates. Teaching efficiencies: MPPT charge stage 98 percent, inverter 97 percent, battery round-trip (cells) 92 percent, charger stage 96 percent. DC-coupled stored path: 0.98 × 0.92 × 0.97 ≈ 87.5 percent from array DC to AC load. AC-coupled stored path: 0.97 (PV inverter) × 0.96 (charger) × 0.92 × 0.97 (discharge) ≈ 83.1 percent. Direct daytime load: DC-coupled through hybrid inverter about 97 percent; AC-coupled through PV inverter about 97 percent — equal. The architectures differ mainly on stored energy, so the penalty matters in proportion to how much energy is stored rather than used directly. A system storing 30 percent of generation loses roughly 0.30 × 4.4 ≈ 1.3 percent of total energy to coupling choice — real, but smaller than tariff or sizing effects.

## Choosing between them

New hybrid installation, high storage fraction, outage charging important: DC coupling usually wins. Existing grid-tie inverter worth keeping, battery added later, array expansion planned independently: AC coupling wins. Off-grid: DC coupling is the classic form, though AC-coupled off-grid with generator integration exists at larger scale. Microinverter arrays are inherently AC-coupled for storage. Compatibility lists, backup power ratings, and who controls curtailment during island operation decide feasibility before efficiency decides preference. Either architecture, badly configured, underperforms the other well configured; commissioning and settings dominate the last few percent.

Path efficiency multiplies stage efficiencies:

$$ η_{path} = η_1 × η_2 × … × η_n,     E_{out} = E_{in} × η_{path} $$

Worked scale: 10 kWh of array energy stored and later delivered. DC-coupled at 87.5 percent delivers 8.75 kWh; AC-coupled at 83.1 percent delivers 8.31 kWh. Difference 0.44 kWh per 10 kWh stored. At 2,500 kWh/year stored throughput and R$0.90/kWh value, annual difference ≈ 110 kWh ≈ R$99. That figure, not a percentage slogan, belongs in the architecture comparison beside retrofit cost differences that may be thousands of reais.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around conversion stages between array, battery, and load. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with conversion stages between array, battery, and load is to test the limiting cases before trusting a detailed model. When conversion stages between array, battery, and load tends toward zero, the result should approach no stored energy and no coupling penalty; when it becomes large, retrofit cost and compatibility should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: percent-level path differences on stored throughput. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** One coupling is simply more efficient and therefore always correct. Efficiency differs by energy path and storage fraction, while retrofit cost, scalability, outage behaviour, and compatibility often dominate. The correct comparison prices the actual stored throughput and the actual installation constraints.

## Worked examples

**Example 1 — Stored-path comparison.** Stage efficiencies as in the text. DC-coupled: 0.98 × 0.92 × 0.97 = 87.5 percent. AC-coupled: 0.97 × 0.96 × 0.92 × 0.97 = 83.1 percent. For 3,000 kWh/year entering storage, delivered difference ≈ 3000 × (0.875 − 0.831) ≈ 131 kWh/year.

**Example 2 — Retrofit economics.** AC-coupled battery retrofit costs R$16,000 reusing the existing inverter. DC-coupled replacement hybrid costs R$21,000 including inverter replacement. Efficiency advantage of DC coupling worth about R$120/year at expected throughput. Simple payback of the extra R$5,000 from efficiency alone exceeds 42 years; AC coupling wins unless backup or expansion features differ materially.

**Example 3 — Outage charging.** During a daytime outage, DC-coupled array charges battery at up to charge-controller rating, say 4 kW, regardless of AC load. AC-coupled array output is limited by battery inverter charge acceptance plus critical load; if battery is full and load is 500 W, grid-tie inverter must curtail to about 500 W by frequency shift. Both work when designed; the control mechanism differs and must be verified.

## Exercises

1. Compute path efficiency: stages 98, 95, and 97 percent in series.
2. Stored throughput 2,000 kWh/year; path efficiencies 88 percent (DC) and 84 percent (AC). Find delivered energy difference and value at R$0.85/kWh.
3. A system uses 75 percent of generation directly at 97 percent efficiency and stores 25 percent at 85 percent path efficiency. Find overall delivered fraction of generated DC energy.
4. State two situations favouring AC coupling and two favouring DC coupling.
5. During island operation with full battery and 400 W critical load, an AC-coupled 5 kW grid-tie inverter must do what, and by what mechanism?
6. Microinverter array plus battery: which coupling is it, and why?

## Solutions

1. η = 0.98 × 0.95 × 0.97 ≈ 90.3 percent.
2. Difference = 2000 × (0.88 − 0.84) = 80 kWh/year. Value ≈ 80 × 0.85 = R$68/year.
3. Delivered fraction = 0.75 × 0.97 + 0.25 × 0.85 = 0.940, about 94.0 percent.
4. AC: retrofit to existing grid-tie inverter; independent array/battery scaling; microinverter array. DC: new hybrid installation; high storage fraction; outage charging simplicity; classic off-grid. Any two each.
5. Curtail output to about load plus any remaining charge acceptance (near 400 W here), typically by battery inverter raising island frequency and grid-tie inverter reducing power per its frequency-watt curve, or by direct communication. Manufacturer-supported coordination required.
6. AC coupling: each module's DC is converted to AC at the roof, so battery charging necessarily occurs from the AC bus through a battery inverter/charger.

## Essay prompts

1. Count conversions for direct and stored energy paths in AC- and DC-coupled systems, quantify efficiency difference at stated throughput, and state when retrofit constraints outweigh it.
2. Island operation in AC-coupled systems: frequency-shift curtailment, compatibility, and commissioning tests. Contrast DC-coupled outage charging.
