# PCB - plan A (draagprint)

Draagprint voor de line follower, afgeleid van het elektrisch schema ([schema_planB](../schema_planB.svg)). De print vervangt de gaatjesprint: de ESP32 DevKit en de DRV8833-module worden in female headers gestoken, de twee MT3608-modules worden op de print gesoldeerd en accu, schakelaar, motoren en sensor worden met draden aangesloten op pinheaders.

![PCB plan A](pcb_planA.png)

## bestanden

| bestand | inhoud |
|---|---|
| [pcb_planA.png](pcb_planA.png) / [pcb_planA.pdf](pcb_planA.pdf) | koperlagen en plaatsing |
| [linefollower_planA_gerbers.zip](linefollower_planA_gerbers.zip) | Gerber- en boorbestanden voor de printfabrikant |
| [genereer_pcb.py](genereer_pcb.py) | plaatsing, netlijst en autorouter |
| [controle_pcb.py](controle_pcb.py) | controle op afstanden tussen netten en op ontbrekende verbindingen |
| [uitvoer_pcb.py](uitvoer_pcb.py) | maakt Gerbers, boorbestanden en afbeeldingen |

Opnieuw genereren: `python3 genereer_pcb.py && python3 controle_pcb.py && python3 uitvoer_pcb.py` (Python 3 met numpy, scipy en matplotlib). Maten van de modules staan bovenaan `genereer_pcb.py`.

## printgegevens

* afmetingen 60 x 104 mm (zelfde als de bodemplaat), 2 lagen, alleen through-hole onderdelen
* pads 1,8 mm met gat 1,0 mm, vias 0,9 mm met gat 0,4 mm, vier montagegaten M3 (3,2 mm) op 3,5 mm van de hoeken
* sporen: signalen 0,4 mm, massa/5 V/motoren 0,8 mm, 6 V 1,0 mm, accuspanning 1,2 mm
* kleinste gemeten afstand tussen koper van verschillende netten: 0,28 mm

## onderdelen op de print

| ref | onderdeel | aansluiting op de print |
|---|---|---|
| U1 | ESP32 DevKit V1 (30 pins) | 2 x female header 1x15, rij-afstand 22,86 mm, USB aan de onderrand |
| U2 | DRV8833-module | 2 x female header 1x6, rij-afstand 15,24 mm |
| U4 | MT3608 step-up A (5,0 V) | 4 pads, IN links, OUT rechts |
| U6 | MT3608 step-up B (6,0 V) | 4 pads, IN links, OUT rechts |
| C1 | elco 470 uF 10 V | radiaal, steek 3,5 mm, naast de motorheaders |
| SW1 | schakelaar | 2-pins header, schuifschakelaar met draden |
| J1 | accu 21700 | 2-pins header (BAT+, BAT-), draden naar de batterijhouder |
| M1, M2 | motoren | 2-pins headers |
| J2 | sensor Yahboom | 4-pins header: RX, TX, 5V, GND |

## netlijst

| net | betekenis | pinnen |
|---|---|---|
| BATP | accu plus naar schakelaar | J1.BAT+, SW1.1 |
| VBAT | geschakelde accuspanning | SW1.2, U4.IN+, U6.IN+ |
| 5V | 5,0 V van step-up A | U4.OUT+, U1.VIN, J2.5V |
| V6 | 6,0 V van step-up B | U6.OUT+, U2.VCC, C1.+ |
| GND | massa | U1.GND (linkerrij, pin 14), U4.IN-, U4.OUT-, U6.IN-, U6.OUT-, U2.GND, J1.BAT-, J2.GND, C1.- |
| AIN1 | GPIO26 | U1.D26, U2.IN1 |
| AIN2 | GPIO27 | U1.D27, U2.IN2 |
| BIN1 | GPIO25 | U1.D25, U2.IN3 |
| BIN2 | GPIO33 | U1.D33, U2.IN4 |
| UART_TX | GPIO17 (TX2) naar sensor RX | U1.TX2, J2.RX |
| UART_RX | GPIO16 (RX2) van sensor TX | U1.RX2, J2.TX |
| M1A, M1B | motor links | U2.OUT1, U2.OUT2, M1 |
| M2A, M2B | motor rechts | U2.OUT3, U2.OUT4, M2 |

Zoals in het schema blijven nSLEEP (EEP) en nFAULT (ULT) van de DRV8833 en de tweede GND van de ESP32 (rechterrij) onaangesloten. De BOOT-knop op het DevKit is de start/stop-knop.

## te controleren voor het bestellen

De productpagina's geven de volgende maten niet. Ze zijn aangenomen en moeten op de echte modules nagemeten worden. Wijkt iets af, pas dan de waarden bovenaan `genereer_pcb.py` aan en genereer opnieuw.

* **DRV8833-module**: aangenomen 2 rijen van 6 pinnen op 2,54 mm, rij-afstand 15,24 mm. De bovenste rij is VCC, GND, OUT1 .. OUT4 en de onderste rij EEP, IN1 .. IN4, ULT, in de richting zoals in de afbeelding. De volgorde op de print van de module zelf is bepalend.
* **MT3608-modules**: aangenomen pads op 33,02 mm (lengte) en 12,70 mm (breedte) van elkaar, volgens het 2,54 mm-raster. Een afwijking van meer dan ongeveer 0,3 mm past niet in de gaten.
* **Montagegaten**: de posities zijn gekozen op de hoeken. De gaten in de bodemplaat staan niet in de mechanische tekening, vergelijk ze met de STL.
* **Header voor de sensor**: de volgorde RX, TX, 5V, GND komt uit het schema, controleer die op de connector van de Yahboom-sensor.

## beperkingen

* De print is niet geopend in KiCad of een Gerber-viewer. De controle is gedaan met een eigen script op de gegenereerde geometrie. Bekijk de Gerbers in een viewer (bijvoorbeeld de online viewer van de fabrikant) voor je bestelt.
* De silkscreen bevat enkel contouren van de modules. De namen van de pinnen staan in de afbeelding.
* Er is geen massavlak, massa loopt via sporen van 0,8 mm.
