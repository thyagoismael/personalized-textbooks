# 1. Numbers, units, and orders of magnitude

A water tank holds 1,000 litres. A tap fills it at 0.5 litres per second. How long does filling take? You do not need a formula from a book. Divide what you need by the rate at which you get it: 1,000 / 0.5 = 2,000 seconds, about 33 minutes. Notice what made that work. The numbers carried units, litres and litres per second, and the units told you which operation made sense. Most errors in physics are not deep. They are unit errors, factor-of-a-thousand errors, and answers nobody checked against reality. This topic builds the checking tools. Everything later in this sprint, and in physics, uses them constantly.

If this is already easy, skip to the exercises. If the exercises are also easy, move to Topic 2.

## 1.1 A number without a unit is incomplete

A **physical quantity** is a number multiplied by a unit: 3 metres, 12 kilograms, 0.5 litres per second. The unit says what kind of thing was measured. The number says how much of it.

Three rules follow, and they are not conventions you may ignore. They are logic.

- You may add or subtract only quantities with the same unit. 3 metres + 2 metres = 5 metres. 3 metres + 2 seconds is not a quantity at all.
- You may multiply and divide any quantities. The units multiply and divide too. Metres divided by seconds gives metres per second, written m/s. That is a speed.
- Both sides of a true equation must have the same unit. If the left side is in metres and the right side comes out in seconds, the equation is wrong, no matter how confident the algebra felt.

This checking method is called **dimensional analysis**. A **dimension** is the kind of quantity: length, time, mass. Units are the measuring sticks for a dimension: metres and kilometres are different units for the same dimension, length.

Worked example. A cyclist travels 18 km in 45 minutes. Find the speed in metres per second.

Convert first. 18 km = 18,000 m. 45 minutes = 45 × 60 = 2,700 s. Speed = distance / time = 18,000 m / 2,700 s = 6.67 m/s. Check the size: 6.67 m/s is 24 km/h, a plausible cycling speed. The answer passes the reality check.

> **Misconception:** "Units are decoration; I will attach the right one at the end." Wrong. Units are part of the quantity. If you drop them during the calculation, you lose your best error detector, and you will eventually add metres to seconds without noticing.

## 1.2 Prefixes: the factor-of-a-thousand trap

Metric prefixes are powers of ten with names. The ones you need now:

| Prefix | Symbol | Factor | Example |
|---|---|---|---|
| kilo | k | 10³ = 1,000 | 1 km = 1,000 m |
| centi | c | 10⁻² = 0.01 | 1 cm = 0.01 m |
| milli | m | 10⁻³ = 0.001 | 1 mm = 0.001 m |
| micro | µ | 10⁻⁶ | 1 µm = 10⁻⁶ m |
| mega | M | 10⁶ | 1 MW = 10⁶ W |
| giga | G | 10⁹ | 1 GW = 10⁹ W |

Note the trap: the symbol **m** means milli as a prefix and metre as a unit. In "mm", the first m is milli, the second is metre. In "m/s" there is no prefix. Context decides, and sloppy reading here costs factors of 1,000.

Worked example. A wire is 0.35 mm thick. Express this in metres. Milli means 10⁻³, so 0.35 mm = 0.35 × 10⁻³ m = 3.5 × 10⁻⁴ m. That is 0.00035 m. If your answer were 3.5 m, the reality check — a wire thicker than a person is tall — would catch it.

## 1.3 Scientific notation

**Scientific notation** writes a number as a value between 1 and 10 multiplied by a power of ten: 18,000 = 1.8 × 10⁴. The exponent counts how many places the decimal point moved.

It exists because physics spans absurd ranges. The mass of an electron is about 9.11 × 10⁻³¹ kg. The mass of the Sun is about 1.99 × 10³⁰ kg. Written out in zeros, both are unreadable and one dropped zero is invisible. In scientific notation, the exponent carries the size, and size errors become visible.

Multiplication and division become exponent arithmetic:

$$ (2 × 10³) × (3 × 10⁴) = 6 × 10⁷ $$

$$ (6 × 10⁷) / (2 × 10³) = 3 × 10⁴ $$

Topic 4 explains why exponents add and subtract. For now, use the rule and check with ordinary numbers when unsure: 2,000 × 30,000 = 60,000,000 = 6 × 10⁷. Correct.

## 1.4 Orders of magnitude and estimation

The **order of magnitude** of a number is its power of ten, roughly. 300 and 900 are both "of order 10² to 10³". Two quantities differ by an order of magnitude when one is about ten times the other.

Estimation means computing with rounded numbers to get the size right before getting the digits right. Example: how many heartbeats in a lifetime? Heart rate about 1 per second. Seconds in a year: 365 × 24 × 3,600 ≈ 3 × 10⁷. Lifetime 80 years: about 80 × 3 × 10⁷ ≈ 2.4 × 10⁹ beats. The exact rate does not matter. The answer is billions, not millions. That distinction is what estimation gives you, and it is often the distinction that decides a practical question: can this battery run this motor, will this tank last a week, is this price plausible.

Use estimation as a guardrail. Before a precise calculation, predict the size. After it, compare. If the calculator says a bicycle trip took 0.002 hours, you do not have a fast bicycle. You have a misplaced decimal.

## 1.5 Significant figures: honest precision

A measurement of 3.2 m claims knowledge to about a tenth of a metre. Writing 3.2000 m claims knowledge to a ten-thousandth. If you did not measure that well, the extra digits are fiction.

**Significant figures** are the digits that carry real information. 3.2 has two. 3.20 has three; the trailing zero was measured. 0.0032 has two; leading zeros only place the decimal point.

Rule of thumb for multiplication and division: the result deserves no more significant figures than the least precise input. 6.67 m/s from 18 km and 45 minutes: both inputs have two significant figures, so 6.7 m/s is the honest answer. In this sprint, give three significant figures unless the problem says otherwise. The point is not pedantry. The point is not claiming knowledge you do not have. That habit matters far beyond arithmetic.

## 1.6 Ratios, percentages, and scaling

A **ratio** compares two quantities by division. A **percentage** is a ratio expressed per hundred. If a motor converts 750 W of electrical power into 600 W of mechanical power, its efficiency is 600/750 = 0.80 = 80%. The missing 20% became heat. Percentages must always answer: percent *of what*? "20% more" without a base is marketing, not measurement.

Scaling is where intuition fails. Double the side of a square and its area multiplies by 4, because area is side × side: (2s)² = 4s². Double the side of a cube and volume multiplies by 8. This is why a water tank twice as wide, tall, and deep holds eight times the water, why large animals need disproportionately thick legs, and why doubling a wire's diameter quarters its electrical resistance per metre. Whenever a quantity depends on a length squared or cubed, small size changes have large effects. Physics will use this repeatedly.

Worked example. A square solar panel 1 m by 1 m produces 200 W. A panel 2 m by 2 m, same technology, produces about how much? Area goes from 1 m² to 4 m², so about 800 W. Not 400 W. The linear guess is the misconception; area is quadratic.

> **Misconception:** "Twice as big means twice as much of everything." Only lengths double. Areas quadruple, volumes multiply by eight, and anything depending on area or volume follows them.

## Summary

Quantities are number × unit. Units obey algebra and expose wrong equations. Prefixes and scientific notation control factors of ten. Estimation predicts size before precision. Significant figures state honestly what you know. Areas scale with length squared, volumes with length cubed.

**What you can now do:** convert units without factor-of-1,000 errors, check an equation by its units, estimate an answer's size before computing it, and catch answers that fail reality.

**Used later in:** every node of the graph, starting with mechanics (units of force and energy) and electricity (prefixes, power).

## Calculation exercises

1. Convert 72 km/h to m/s. Convert 15 m/s to km/h.
2. A pump moves 240 litres in 4 minutes. Give the flow rate in litres per second and in cubic metres per second. (1 m³ = 1,000 litres.)
3. Write in scientific notation: (a) 0.000045 m, (b) 3,200,000 W, (c) 0.75 kg.
4. Compute (4 × 10⁵) × (2 × 10⁻³) and (9 × 10⁸) / (3 × 10⁵).
5. A room is 4.0 m by 3.0 m, height 2.5 m. Find floor area and volume. A second room has every dimension doubled. By what factor do area and volume grow?
6. Estimate the number of seconds in one week, in scientific notation. Then estimate how many litres of water a person drinks in a year at 2 litres per day.
7. An electric shower is rated 5,500 W. It runs 10 minutes. Energy = power × time. Find the energy in joules (1 W = 1 J/s) and in kilowatt-hours (1 kWh = 3.6 × 10⁶ J).
8. A price rises from R$80 to R$92. What is the percentage increase? Later it falls from R$92 back to R$80. What is the percentage decrease? Why are the two percentages different?

## Solutions

1. 72 km/h = 72,000 m / 3,600 s = **20 m/s**. Shortcut: divide km/h by 3.6. 15 m/s × 3.6 = **54 km/h**.
2. 240 L / 240 s = **1.0 L/s**. In cubic metres: 1.0 L = 0.001 m³, so **0.001 m³/s** = 1.0 × 10⁻³ m³/s.
3. (a) **4.5 × 10⁻⁵ m**. (b) **3.2 × 10⁶ W**. (c) **7.5 × 10⁻¹ kg**.
4. (4 × 2) × 10⁵⁻³ = **8 × 10²**. (9/3) × 10⁸⁻⁵ = **3 × 10³**.
5. Area = 4.0 × 3.0 = **12 m²**. Volume = 12 × 2.5 = **30 m³**. Doubled dimensions: area ×**4** (48 m²), volume ×**8** (240 m³).
6. One week: 7 × 24 × 3,600 = 604,800 s ≈ **6.0 × 10⁵ s**. Water: 2 × 365 = **730 litres**, of order 10³ litres.
7. Energy = 5,500 J/s × 600 s = **3.3 × 10⁶ J**. In kWh: 3.3 × 10⁶ / 3.6 × 10⁶ ≈ **0.92 kWh**. Check: a 5.5 kW shower for one sixth of an hour uses 5.5/6 ≈ 0.92 kWh. Consistent.
8. Increase: (92 − 80)/80 = 12/80 = **15%**. Decrease: (92 − 80)/92 = 12/92 ≈ **13%**. The base changed: the first percentage is of 80, the second of 92. A percentage without its base is incomplete information.

## Essay prompts

1. Explain to a shopkeeper, without formulas, why "the price went up 15% and then down 15%, so we are back where we started" is false. Use a concrete price.
2. A calculation gives the mass of a bicycle as 1.5 × 10⁴ kg. You do not know where the error is. Explain what you can still conclude, and what you would check first.
3. Why does doubling the diameter of a water pipe more than double the flow it can carry? Answer in words, using area. What would break in your reasoning if flow depended on circumference instead of cross-sectional area?
