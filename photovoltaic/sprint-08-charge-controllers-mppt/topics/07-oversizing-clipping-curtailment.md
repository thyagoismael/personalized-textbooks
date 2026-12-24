# Topic 7 — Oversizing, Clipping, and Curtailment

Array, controller, and battery capacities need not match at peak power, and often should not. Deliberate oversizing of the array relative to controller or battery improves cloudy-day and winter harvest at the cost of clipping peak power on bright days. Curtailment — the controller intentionally harvesting less than available — is the normal mechanism when batteries are full or current limits bind. Understanding the difference between clipping as design and clipping as waste is an economic calculation, not a rule of thumb.

## Why oversize the array

Module power is cheap relative to electronics, batteries, and installation labour. An array oversized by 30 percent relative to controller output reaches full charging current earlier in the morning, holds it later into the afternoon, and produces usefully more under cloud, while clipping only near solar noon on clear days. Annual energy loss from clipping is far smaller than peak-power clipping suggests, because irradiance spends little time at maximum: a system clipping 20 percent of peak power may lose only 2–5 percent of annual energy, while gaining 15–25 percent in winter and cloudy conditions. The same logic justifies DC/AC ratios above 1.0 in grid-tie inverters.

Battery-side oversizing has separate logic. A large array relative to battery capacity finishes bulk early and spends the afternoon in absorption taper, wasting potential harvest unless daytime loads absorb it. A small array relative to battery never finishes absorption, sulfating lead-acid. The array-to-battery ratio must satisfy charge-acceptance and recovery requirements: after two cloudy days, one clear day should restore full charge. That recovery criterion often sizes the array more than average energy balance does.

## Clipping mechanics and limits

When array power exceeds controller output capability, the tracker moves the operating point up the voltage curve toward V_{oc}, reducing current until output sits at its limit. The array runs cooler than at maximum power in the sense of converting less; unconverted irradiance becomes heat in the modules, as it does under any curtailment. Manufacturers specify maximum array power or maximum oversizing ratio, commonly 1.3–1.5 times rated output power, and maximum array short-circuit current, which remains an absolute limit regardless of clipping. Exceeding specified oversizing can void warranty and overheat input stages even though output is limited, because input components still see array voltage and fault currents.

Curtailment also occurs at full battery: absorption taper and float demand only a fraction of array capability, so most midday potential is curtailed in a well-sized off-grid system in summer. That surplus is an opportunity: opportunity loads — water heating, pumping, ice making, vehicle charging — switched on when the battery reaches absorption convert curtailment into stored services. Controller auxiliary relays and inverter smart-load functions exist for this. Energy that would be curtailed has zero marginal cost, which inverts normal efficiency reasoning: even a wasteful use beats discarding it.

## Economic framing

Compare marginal costs. Extra module capacity costs roughly R$ 2–4 per watt installed at teaching prices; extra controller capacity costs more per watt and buys only peak energy. Extra battery capacity buys autonomy at high cost per kilowatt-hour. The optimum typically oversizes array moderately, sizes controller to accept the array safely with accepted clipping, and sizes battery to the autonomy requirement. Sensitivity runs the other way in winter-dominated or reliability-critical systems, where every winter watt-hour is valuable and clipping is irrelevant because peaks never reach the limit.

Monitoring reveals actual clipping: flat-topped power curves at the controller limit on clear days. Occasional flat tops are design; flat tops from 09:00 to 15:00 daily indicate array far beyond controller or battery acceptance, and capital stranded unless loads grow.

Battery acceptance imposes a second, softer clipping limit. Even with controller headroom, a nearly full battery accepts little current, so array potential is curtailed through absorption regardless of controller size. Oversizing the array therefore helps most when batteries are discharged or daytime loads are large; in systems that reach absorption by mid-morning daily, extra array buys almost nothing until loads or storage grow. Sizing studies should simulate or at least reason through the daily state-of-charge trajectory, not just peak powers.

Degradation and soiling shift the balance over years: an array oversized when new may be exactly matched when aged and dirty, which is a further argument for moderate initial oversizing where module prices allow. The controller, by contrast, does not degrade in rating, so headroom bought there persists.

The quantitative habit to retain is checking the operating point actually achieved against the operating point available, at the temperature, state of charge, and load condition of the moment, rather than comparing nameplate figures measured under unrelated conditions.

Grid-export systems face the same arithmetic with export limits replacing battery acceptance: oversizing behind a fixed export cap clips noon peaks while filling morning and evening shoulders, often improving self-consumption economics.

Weather variability means the optimum ratio depends on climate: cloudy maritime sites reward oversizing more than clear desert sites where peaks are reliable and clipping is guaranteed daily.

> **Misconception:** Clipping is always waste and array peak power must never exceed controller rating. Peak power occurs briefly; annual energy is the integral. Moderate oversizing buys morning, evening, cloudy, and winter energy at module prices, sacrificing a small slice of noon peaks. The real errors are exceeding manufacturer oversizing and short-circuit limits, and oversizing so far that flat-topped days strand capital.

## Worked examples

**Example 1 — Clipping energy estimate.** Array peak 3.6 kW, controller output limit 3.0 kW. On a clear day, power follows a sine peaking at 3.6 kW over 8 hours. Clipping occurs while sine exceeds 3.0/3.6 = 0.833 of peak. The clipped cap is a small fraction of daily energy: integrating, the loss is roughly 3 percent of the clear-day total, while a 20 percent larger array gains close to 20 percent on overcast days when power stays below the limit. Annual loss is smaller still because many days never clip.

**Example 2 — Recovery sizing.** Battery usable window requires replacing 6 kWh after cloudy weather, plus 1.5 kWh daytime loads, in one clear day of 5 peak sun hours with system efficiency 0.8. Required array ≈ 7.5/(5 × 0.8) ≈ 1.9 kW. Average-energy sizing for 3 kWh/day load would suggest about 0.75 kW, which could never recover the bank in a day. Recovery, not average, sizes this array.

**Example 3 — Opportunity load.** Battery reaches absorption at 11:00; array could produce 2.5 kW, charging taper takes 0.4 kW, house loads 0.3 kW. Surplus 1.8 kW for 4 hours is 7.2 kWh curtailed. A 1.5 kW water-heating element switched by auxiliary relay absorbs most of it, displacing other fuel or electricity at zero marginal energy cost.

## Exercises

1. Array peak 5 kW, controller limit 4 kW. Peak clipping is what percentage? Explain why annual energy loss is much smaller.
2. Manufacturer allows oversizing to 1.4 times rated output power and maximum array I_{sc} of 60 A. Controller output rating 3 kW at 48 V. Array proposed: 4.5 kW, I_{sc} 55 A. Check both limits.
3. After an outage, 8 kWh must be replaced in one day with 4.5 peak sun hours and efficiency 0.78, while supplying 2 kWh daytime load. Find required array power.
4. Surplus curtailment averages 1.2 kW for 3.5 hours on 200 days per year. How much energy is available to opportunity loads annually?
5. A system shows flat-topped charging at controller limit from 08:30 to 15:30 on clear days. Diagnose and give two remedies with different costs.
6. Winter peak array power is 55 percent of summer peak. Controller sized to summer peak without clipping. What oversizing ratio would still avoid winter clipping, and what summer clipping results?

## Solutions

1. Peak clipping = 1/5 = 20 percent of peak power. Irradiance near maximum is brief and many days are cloudy or winter, so clipped energy is a small share of the annual integral, typically a few percent.
2. Oversizing ratio = 4.5/3.0 = 1.5, exceeding the 1.4 limit: not permitted despite I_{sc} 55 A passing the 60 A limit. Reduce array or enlarge controller.
3. Total energy needed 10 kWh; array = 10/(4.5 × 0.78) ≈ 2.85 kW.
4. Energy = 1.2 × 3.5 × 200 = 840 kWh/year.
5. Array greatly exceeds controller or battery acceptance. Remedies: add daytime/opportunity loads or battery capacity (uses surplus), or accept clipping if winter gain justified the array; replacing the controller with a larger unit is the direct but costlier fix if noon energy has value.
6. Winter peak 0.55 of rating; oversizing to 1/0.55 ≈ 1.82 times would just avoid winter clipping but clip heavily in summer, beyond typical manufacturer limits. Practical oversizing is a compromise near 1.2–1.4.

## Essay prompts

1. Oversizing trades clipped noon peaks for morning, evening, cloudy, and winter energy. Build the quantitative and economic case, including manufacturer limits and recovery-after-cloud sizing.
2. Curtailment is normal in off-grid systems. Analyse opportunity loads, auxiliary relays, and the zero-marginal-cost logic, with an energy estimate for a stated system.
