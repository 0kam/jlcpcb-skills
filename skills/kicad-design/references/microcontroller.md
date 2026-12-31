# Microcontroller boards

## Design and review

1. Establish supply and IO voltages, peripherals, timing, power budget, available
   programmer, firmware platform and assembly method. Map the exact orderable
   package against the manufacturer's pinout. Record each pin's number, net,
   alternate function and reset state. Check programming and boot access before
   assigning peripheral pins. Do not repurpose reserved pins silently.
2. Check regulator headroom, input protection, local bypass capacitors, analog
   reference, clock and reset requirements against the datasheet. Flag only
   genuine external rails. Check return paths under sensitive signals, including
   cuts in a ground pour. Check pad numbers from the board top and from the
   actual assembly side. Verify access for probes, plugs and rework on both sides.
3. Use scripts/sensor.json and scripts/sensor.c as a worked example. For a
   different board, change firmware pin mappings and thresholds explicitly.
   The generator expects every numbered pin mapped. Use KiCad for symbols with
   unhandled or intentionally unused pins. Never invent a connection to pass ERC.
4. For assembly, keep the factory BOM and CPL consistent per side. Check
   placement.csv against both renders and the vendor preview. It is a raw
   KiCad export, not a corrected JLCPCB CPL. A copper pour is not evidence
   that every ground pad has a continuous low-impedance return.

## sensor example

32 × 26 mm, two layers. [Microchip ATtiny202/402 pinout, p. 13](https://ww1.microchip.com/downloads/en/DeviceDoc/ATtiny202-402-AVR-MCU-with-Core-Independent-Peripherals_and-picoPower-40001969A.pdf#page=13).
Use the 8-pin SOIC ATtiny202-SS. The example assumes a regulated 3.3 V source.
No regulator, USB, battery charger or reverse-polarity protection is provided.

- J1 (2.54 mm): 1 VCC, 2 UPDI to PA0 (U1.6), 3 GND. Use a 3.3 V compatible
  programmer and match functions by name. Choose one supply, check the
  programmer's target power settings and do not tie two supplies together.
- U1.1 VCC, U1.8 GND. C1 100 nF 0805 between them. J2 exposes PA1, PA2,
  PA3 (U1.4, U1.5, U1.7), in that order. J2 has no ground or supply.
- R1 10 kΩ from VCC to SENSE. TH1 10 kΩ at 25 °C, nominal B3950 NTC from
  SENSE to GND. Both 0805. PA6 (U1.2, ADC0 AIN6) reads the divider.
- PA7 (U1.3) drives R2 1 kΩ then D1 red LED, cathode to GND. Both 0805
  on the back. K indicates the cathode. Verify exact footprints and polarity.
- A nominal 10-bit reading is 1024 × Rntc/(10000 + Rntc) using VDD as
  reference. With Rntc = 10000 × exp(3950 × (1/T − 1/298.15)), T in kelvin,
  expect about 512 at 25 °C, 456 at 30 °C, 478 at 28 °C. LED on at ≤456,
  off at ≥478. The gap prevents flicker around the threshold.

## Optional firmware build and bench check

From the generated sensor folder, with an AVR toolchain supporting ATtiny202:

```sh
avr-gcc -mmcu=attiny202 -Os -Wall -Wextra -Werror -o sensor.elf sensor.c
avr-size sensor.elf
avr-objcopy -O ihex -R .eeprom sensor.elf sensor.hex
```

These commands do not program the chip. Before power-up inspect orientation,
solder joints and rail shorts. Verify supply and divider voltage with a meter.
Use a matching UPDI tool only after confirming the specific target and pinout.
Test warming and cooling against a reference thermometer. Check tolerances,
self-heating, response time and sensor faults. An open sensor can leave the
LED off. This is an uncalibrated bench indicator, unsuitable for protection.
