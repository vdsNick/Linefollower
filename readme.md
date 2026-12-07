# LineFollower - plan B

Autonome linefollower robot - syntheseproject HOGENT - **plan B**: een robot opgebouwd met breakout boards. Een **ESP32** stuurt hem aan met een PID-regeling. Je bedient hem draadloos via een **WiFi-webpagina** en de instellingen worden in het flashgeheugen bewaard. Deze versie gebruikt **N20-motoren van 1000 rpm** en een **21700 Li-ion batterij**.

> **Status**: gebouwd, getest en gereden. De robot heeft effectief gereden en haalde een snelheid van **0,47 m/s**. Waarden met "±" of "(schatting)" zijn berekend of geschat, niet gemeten.

![3D-model chassis](images/chassis_3d.png)

![mechanische layout](images/mechanisch_planB.png)

## specifications

| | |
|---|---|
| **microcontroller** | ESP32 DevKit V1 (ESP32-WROOM-32, dual core 240 MHz) |
| **motors** | 2x N20 micro metal gear motor 6V, 1000 rpm |
| **h-bridge** | DRV8833 breakout (dubbele mosfet h-brug, VM 2,7 .. 10,8 V), gevoed op 6,0 V door een eigen step-up (MT3608), pwm 20 kHz |
| **sensors** | Yahboom 8-kanaals IR lijnsensor, analoge waardes via UART (8 x 0..4095) |
| **batteries** | 1x 21700 Li-ion cel 3,6 V (4000 mAh) in batterijhouder, 2x MT3608 step-up: 5,0 V voor ESP32 en sensor, 6,0 V voor de h-brug |
| **wireless communication** | WiFi access point "LineFollower" + webpagina met websocket (http://192.168.4.1) |
| **chassis** | 3D-geprinte bodemplaat 60 x 104 x 4 mm ([mainLineFollower3.stl](technische%20tekeningen/mechanisch/mainLineFollower3.stl)) met bal-roller ([BOLLROL3.stl](technische%20tekeningen/mechanisch/BOLLROL3.stl)) |
| **distance sensor - motors** | ± 80 mm (streefwaarde, richtlijn leerpad 8 .. 12 cm) |
| **weight** | ± 190 g (schatting, de 21700 cel weegt zelf ± 70 g) |
| **speed** | **0,53 m/s** (gemeten, effectief gereden; theoretisch maximum zie hieronder) |
| **kostprijs** | ± € 47 (richtprijs incl. btw, zonder verzending, zie [bill of materials](bill%20of%20materials/readme.md)) |

## chassis (3D print)

| bestand | afmetingen (mm) | functie |
|---|---|---|
| [mainLineFollower3.stl](technische%20tekeningen/mechanisch/mainLineFollower3.stl) | 60 x 104 x 4 | bodemplaat, het chassis van de robot |
| [BOLLROL3.stl](technische%20tekeningen/mechanisch/BOLLROL3.stl) | 21 x 38 x 13 | houder voor de ball caster |
| [testbat.stl](technische%20tekeningen/mechanisch/testbat.stl) | in het bestand 83 x 37 x 43 | test voor de batterijhouder.

De afmetingen zijn berekend uit de STL-bestanden. De cel (21 x 70 mm) ligt in de lengterichting van de plaat (104 mm lang, 60 mm breed).

![balroller](images/ballroller_3d.png)

## motoren en snelheid (berekening)

De N20 motor is een 6V-versie van 1000 rpm. Een eigen step-up (B) houdt de motorspanning op 6,0 V, ook als de cel (3,0 .. 4,2 V) leegloopt. Met wielen van 34 mm (omtrek 0,107 m):

| spanning op de motor | toerental | snelheid |
|---|---|---|
| 6,0 V (nominaal, step-up B) | 1000 rpm | 1,78 m/s |

De echte snelheid ligt lager door belasting en wrijving. Tijdens het rijden is een snelheid van **0,53 m/s** gemeten.

## batterij 21700

| punt | keuze |
|---|---|
| cel | 21700 Li-ion, 4000 mAh (past in de houder) |
| houder | 1x 21700 batterijhouder, pinnen waar je draden aan soldeert |
| laden | er zit geen lader of beveiliging in de robot: neem de cel voor het opladen uit de houder en laad hem op met een geschikte lipo-lader (Li-ion) |
| spanning | 3,0 .. 4,2 V, via schakelaar SW1 naar twee step-ups: step-up A (5,0 V) voor ESP32 en sensor, step-up B (6,0 V) voor de DRV8833 en de motoren |
| afmetingen | 21 mm diameter x 70 mm lang |

De batterij gaat lang genoeg mee en het is duidelijk zichtbaar wanneer ze te plat raakt. De cel raakt zeer moeilijk beschadigd.

## software in het kort

* **2 cores**: core 1 leest de sensor, berekent de positie en de PID en stuurt de motoren aan bij **elk sensorframe**. Core 0 doet WiFi, de webpagina en de websocket, zodat de regeling nooit door de communicatie geblokkeerd wordt.
* **lijnpositie**: gewogen gemiddelde van 8 gekalibreerde sensoren (fout -7 .. +7), met ruisdrempel.
* **PID** met gefilterde D-term en begrensde I-term (anti windup).
* **snelheidsprofiel**: volle snelheid rechtdoor, afremmen in bochten (`curve`, `curveSt`), zacht optrekken (`accel`).
* **motoren**: compensatie van de dode zone (`runPwm`), startpuls (`kickPwm`), trim per wiel.
* **lijn kwijt**: maximaal sturen naar de kant waar de lijn het laatst was. **Kruispunt**: rechtdoor.
* **veiligheid**: komt er 150 ms geen sensorframe binnen, dan gaan de motoren uit.
* **start/stop**: via de webpagina, de **spatiebalk** (stop) of de **BOOT-knop** op de robot (hardware interrupt).
* **instellingen**: meer dan 20 parameters, live aanpasbaar op de webpagina en bewaard in flash (Preferences, de EEPROM-emulatie van de ESP32).

## schema

| van | naar |
|---|---|
| cel + | schakelaar SW1, daarna step-up A IN+ en step-up B IN+ |
| step-up A (MT3608, 5,0 V) OUT+ | ESP32 VIN (EXT_5V), sensor 5V |
| step-up B (MT3608, 6,0 V) OUT+ | DRV8833 VM, C1 470 uF (naar GND) |
| ESP32 GPIO26 / GPIO27 | DRV8833 AIN1 / AIN2 (linker motor) |
| ESP32 GPIO25 / GPIO33 | DRV8833 BIN1 / BIN2 (rechter motor) |
| DRV8833 nSLEEP en nFAULT | niet aangesloten |
| sensor TX / RX | ESP32 GPIO16 (RX2) / GPIO17 (TX2) |
| alle GND's | samen: cel -, step-up A en B, DRV8833, ESP32 GND1 en sensor (ESP32 GND2 en GND3 blijven vrij) |
| BOOT-knop (GPIO0) | start / stop (zit op het DevKit bord) |

Regel step-up A af op 5,0 V en step-up B op 6,0 V voordat je de ESP32, de sensor en de DRV8833 aansluit. Controleer of de sensor-TX op 3,3 V werkt, anders een spanningsdeler gebruiken.

![elektronisch schema](images/schema_planB.png)

## inhoud van deze repository

| map | inhoud |
|---|---|
| [bill of materials](bill%20of%20materials/readme.md) | alle onderdelen, aantallen, aankoopbron en prijs ([csv](bill%20of%20materials/bom.csv)) |
| [technische tekeningen/elektronisch](technische%20tekeningen/elektronisch/readme.md) | elektronisch schema ([pdf](technische%20tekeningen/elektronisch/schema_planB.pdf) + [svg bron](technische%20tekeningen/elektronisch/schema_planB.svg)) |
| [technische tekeningen/mechanisch](technische%20tekeningen/mechanisch/readme.md) | 3D-modellen (STL) en mechanische layout ([pdf](technische%20tekeningen/mechanisch/mechanisch_planB.pdf) + [svg bron](technische%20tekeningen/mechanisch/mechanisch_planB.svg)) |
| [code/proof of concepts](code/proof%20of%20concepts/readme.md) | blink, h-brug, sensor, start/stop interrupt, draadloze communicatie |
| [code/basis](code/basis/readme.md) | basisprogramma: commando's via WiFi + USB, flash-opslag, vaste cyclus, interrupt |
| [code/finaal](code/finaal/readme.md) | finale linefollower code (sensor, PID, motoren, webpagina) |
| [instructable](instructable/readme.md) | stappenplan om de robot na te bouwen |
| [gebruiksaanwijzing](gebruiksaanwijzing/readme.md) | gebruik, webpagina, kalibratie, parameters, tunen |
| [datasheets](datasheets/readme.md) | datasheets van de gebruikte componenten |
| [parcours](parcours) | testparcours (pdf) |

## testresultaten

| datum | parcours | vMax | Kp / Ki / Kd | rondetijd | gem. snelheid | opmerking |
|---|---|---|---|---|---|---|
| | | | | | 0,53 m/s | robot heeft effectief gereden |

> Prioriteit 1: eerst **3 toeren** foutloos rijden, pas daarna sneller maken (zie [gebruiksaanwijzing - tunen](gebruiksaanwijzing/readme.md#tunen-snel-en-betrouwbaar)).
