# Evaluation — PV-023 Storage System Design and BMS

Sprint UUID: 4459df70-0ccf-4823-bc7a-d2aa39a2e251

Only this evaluation is fed back. Answer all, show working and assumptions, no solutions in this PDF, submit with the UUID quoted exactly. Roughly ninety minutes, without notes first. Generic teaching values are used throughout; where regulation or current rules matter, state that they change and must be checked, rather than inventing specific current requirements.

## Calculation questions

1. A battery has nominal capacity 16 kWh. Design depth of discharge is 70% and discharge-path efficiency 96%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 16.1 kWh usable.
2. Usable stored energy is 6 kWh and critical loads average 600 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.
3. A battery bank is rated 100 Ah. It is discharged at 0.2C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
4. A passive balancer bleeds a lithium iron phosphate cell at 3.4 V through 20 Ω. Find bleed current and resistor power. How long to remove 0.2 Ah of excess charge at that current, approximately?
5. A 240 Ah bank discharges at 15 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.2 A then persists for 24 h; find the resulting SOC error if never recalibrated.
6. A battery enclosure dissipates 450 W of losses. Thermal resistance to ambient is 0.06 K/W. Find steady temperature rise. Separately, if cooling failed and the 50 kg pack (specific heat about 900 J/(kg·K)) absorbed all loss heat for 2 h, estimate its temperature rise.
7. Charging takes 6 kWh valued at R$ 0.4/kWh. Round-trip efficiency is 88% and discharged energy is valued at R$ 1.1/kWh. Find discharged energy, gross margin per cycle, and the break-even price ratio.
8. A pack uses 16 lithium iron phosphate cells in series (nominal 3.2 V each) and 1 such strings in parallel; each cell is 75 Ah. Find nominal pack voltage, capacity, and energy. (Design arithmetic only; building packs from loose cells is not a casual project.)
9. An inverter/battery system rated 10 kW at 25 °C derates by 1% of rating per °C above 25 °C in this teaching model. Find available power at 45 °C ambient.
10. A 8 kWh battery is rated for 3,000 cycles at 90% depth of discharge and costs a generic R$ 26,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
11. A hybrid inverter charges at 6 kW into a battery needing 16 kWh stored, with charging efficiency 90%. Estimate recharge time and energy drawn from the source.
12. Critical loads are: lighting 80 W for 6 h/day, refrigerator (mean) 80 W for 24 h/day, router and phones 20 W for 24 h/day, fan 70 W for 4 h/day. Usable battery energy is 8 kWh with no recharge. Find daily critical energy and autonomy in days.

## Essay questions

1. Write a storage requirement and select architecture: usable energy, power chain, duty, reserve, coupling, and BMS evidence required from products.
2. BMS, SOC/SOH estimation, and balancing: explain functions, drift, flat-OCV chemistry implications, and mismatch limits with numbers.
3. Thermal design and siting: losses, temperature rise, derating, ageing, and safe siting principles with checks against manufacturer and current rules.
4. Backup and lifecycle economics: tier critical loads, compute autonomy scenarios, throughput cost, and replacement/end-of-life plan.

## Self-report

Rate 1–5: storage design requirements: power, energy, and duty; battery management systems: functions and architecture; state of charge and state of health estimation; cell balancing: passive, active, and mismatch; thermal management, derating, and temperature limits; hybrid inverter integration and ac/dc coupling; backup design and critical-load prioritisation; storage safety, siting, degradation economics, and end of life. One idea to re-teach differently.
