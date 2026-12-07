# elektronisch schema - plan B

* printout: [schema_planB.pdf](schema_planB.pdf)
* origineel bestand: [schema_planB.svg](schema_planB.svg)
* pcb (plan A): [pcb_planA](pcb_planA/readme.md), draagprint met Gerbers voor dit schema

![schema](../../images/schema_planB.png)

## aansluitingen

| van | naar | net |
|---|---|---|
| cel + | schakelaar SW1 | BAT+ |
| SW1 (uitgang) | step-up A IN+, step-up B IN+ | VBAT (3,0..4,2V) |
| cel - | alle GND's | GND |
| step-up A (MT3608) OUT+ (5,0V) | ESP32 VIN (EXT_5V), sensor 5V | +5V |
| step-up B (MT3608) OUT+ (6,0V) | DRV8833 VM, C1 | VM |
| ESP32 GPIO26 / GPIO27 | DRV8833 AIN1 / AIN2 | linker motor M1 |
| ESP32 GPIO25 / GPIO33 | DRV8833 BIN1 / BIN2 | rechter motor M2 |
| DRV8833 AOUT1 / AOUT2 | M1 | |
| DRV8833 BOUT1 / BOUT2 | M2 | |
| DRV8833 nSLEEP en nFAULT | niet aangesloten | |
| sensor TX | ESP32 GPIO16 (RX2) | SENS_TX |
| ESP32 GPIO17 (TX2) | sensor RX | SENS_RX |
| ESP32 GPIO0 | BOOT-knop → GND (op het DevKit) | BTN |

## aandachtspunten

* Alle GND's zijn fysiek met elkaar verbonden: cel, step-up A en B, DRV8833, ESP32 (GND1) en sensor. De ESP32-pinnen GND2 en GND3 worden niet aangesloten.
* Er zijn **4 positieve spanningen** die nooit met elkaar verbonden mogen worden:
  * **VBAT**: de 21700-cel (3,0..4,2V) tot aan de twee step-ups
  * **+5V**: van step-up A naar de ESP32 (VIN) en de sensor
  * **VM**: 6,0V van step-up B naar de h-brug
  * **+3V3**: van de spanningsregelaar op het ESP32 DevKit (logica), wordt niet extern gebruikt
* De motoren worden via de DRV8833 gevoed uit **step-up B (6,0V, de nominale motorspanning)**, nooit uit de 5V of 3V3 (VM 2,7..10,8V is in orde).
* **MT3608**: regel step-up A af op **5,0V** en step-up B op **6,0V voordat** je de ESP32, de sensor en de DRV8833 aansluit. Een step-up levert standaard vaak meer.
* **ESP32-pinnen zijn 3,3V-logica.** Controleer in de datasheet van de Yahboom-sensor dat zijn TX op 3,3V werkt. Zendt hij op 5V, plaats dan een spanningsdeler (bv. 1k/2k) tussen sensor-TX en GPIO16.
* **GPIO0** is een strapping pin: de knop mag niet ingedrukt zijn tijdens het opstarten (anders gaat de ESP32 in downloadmodus).
* GPIO25, 26, 27 en 33 zijn vrije uitgangen zonder bootfunctie, dus geschikt voor pwm.
* C1 (470 µF) over VM, vlak bij de DRV8833, dempt de stroompieken van de motoren.
* **Batterij**: 1x 21700 Li-ion cel in een houder, zonder beveiliging of lader in de robot (zie [bill of materials](../../bill%20of%20materials/readme.md)). De batterij gaat lang mee, maar voor de veiligheid meet om de 10min de spanning van de batterij met een externe multiemeter zodat hij nooit onder de 2.5V komt. Neem de cel voor het opladen uit de houder en laad hem op met een geschikte lipo-lader.
