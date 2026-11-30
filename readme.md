# LineFollower - plan B

Autonome linefollower robot - syntheseproject HOGENT - **plan B**: een robot opgebouwd met breakout boards. Een **ESP32** stuurt hem aan met een PID-regeling en je bedient hem draadloos via een **WiFi-webpagina**. Deze versie gebruikt **N20-motoren van 800 rpm** en een **21700 Li-ion batterij**.

**Status**: ontwerpvoorstel, nog niet gebouwd. Waarden met "±" of "(schatting)" zijn berekend of geschat, niet gemeten.

## specifications

| | |
|---|---|
| **microcontroller** | ESP32 DevKit V1 (ESP32-WROOM-32, dual core 240 MHz) |
| **motors** | 2x N20 micro metal gear motor 6V, **800 rpm** |
| **h-bridge** | DRV8833 breakout (dubbele mosfet h-brug, VM 2,7 .. 10,8 V), pwm 20 kHz |
| **sensors** | Yahboom 8-kanaals IR lijnsensor, analoge waardes via UART (8 x 0..4095) |
| **batteries** | 1x **21700 Li-ion cel** 3,6 V (4000 mAh) in batterijhouder, MT3608 step-up naar 5 V, TP4056 lader (USB-C) |
| **wireless communication** | WiFi access point "LineFollower" + webpagina met websocket (http://192.168.4.1) |
| **chassis** | 3D-geprinte bodemplaat **60 x 104 x 4 mm** ([mainLineFollower3.stl](technische%20tekeningen/mechanisch/mainLineFollower3.stl)) met bal-roller ([BOLLROL3.stl](technische%20tekeningen/mechanisch/BOLLROL3.stl)) |
| **distance sensor - motors** | ± 80 mm (streefwaarde, richtlijn leerpad 8 .. 12 cm) |
| **weight** | ± 190 g (schatting, de 21700 cel weegt zelf ± 70 g) |
| **speed** | *in te vullen na de test* (minimum 0,5 m/s, theoretisch maximum zie hieronder) |
| **kostprijs** | ± € 48 (richtprijs incl. btw, zonder verzending), zie [bill of materials](bill%20of%20materials/readme.md) |

## chassis (3D print)

| bestand | afmetingen (mm) | functie |
|---|---|---|
| [mainLineFollower3.stl](technische%20tekeningen/mechanisch/mainLineFollower3.stl) | 60 x 104 x 4 | bodemplaat, het chassis van de robot |
| [BOLLROL3.stl](technische%20tekeningen/mechanisch/BOLLROL3.stl) | 21 x 38 x 13 | houder voor de ball caster |
| [testbat.stl](technische%20tekeningen/mechanisch/testbat.stl) | in het bestand 830 x 370 x 430 | test voor de batterijhouder. De afmetingen in het bestand zijn vermoedelijk een factor 10 te groot (dan 83 x 37 x 43 mm). Controleer de schaal voor het slicen. |

De afmetingen zijn berekend uit de STL-bestanden. De cel (21 x 70 mm) ligt in de lengterichting van de plaat (104 mm lang, 60 mm breed).

## motoren en snelheid (berekening)

De N20 motor is een 6V-versie van 800 rpm. De robot werkt op 1S (3,0 .. 4,2 V), dus de motor draait lager dan zijn nominaal toerental. Met wielen van 34 mm (omtrek 0,107 m):

| spanning op de motor | toerental (schatting) | snelheid |
|---|---|---|
| 6,0 V (nominaal) | 800 rpm | 1,42 m/s |
| 4,2 V (cel vol) | ± 560 rpm | ± 1,0 m/s |
| 3,6 V (nominaal van de cel) | ± 480 rpm | ± 0,85 m/s |

De echte snelheid ligt lager door belasting en wrijving. Meten met de eerste testrondes.

## batterij 21700

| punt | keuze |
|---|---|
| cel | 21700 Li-ion zonder beveiliging, 4000 mAh (past in de houder) |
| houder | 1x 21700 batterijhouder, pinnen waar je draden aan soldeert |
| laden en beveiliging | TP4056 module met protection circuit via USB-C (1 A is ruim in orde voor een cel van 4000 mAh) |
| spanning | 3,0 .. 4,2 V, motoren rechtstreeks uit de cel via de DRV8833, 5 V voor ESP32 en sensor via de MT3608 |
| afmetingen | 21 mm diameter x 70 mm lang |

Laad nooit onbewaakt op en ontlaad niet onder 3,0 V.

## schema (voorstel)

| van | naar |
|---|---|
| cel + (via schakelaar) | DRV8833 VM, MT3608 VIN, C1 100 uF, C2 100 nF |
| cel + (vóór schakelaar) | TP4056 B+ (opladen kan ook als de robot uit staat) |
| MT3608 uitgang 5,0 V | ESP32 VIN, sensor 5V |
| ESP32 GPIO26 / GPIO27 | DRV8833 AIN1 / AIN2 (linker motor) |
| ESP32 GPIO25 / GPIO33 | DRV8833 BIN1 / BIN2 (rechter motor) |
| ESP32 3V3 | DRV8833 nSLEEP |
| sensor TX / RX | ESP32 GPIO16 (RX2) / GPIO17 (TX2) |
| BOOT-knop (GPIO0) | start / stop |

Regel de MT3608 af op 5,0 V voordat je de ESP32 aansluit. Controleer of de sensor-TX op 3,3 V werkt, anders een spanningsdeler gebruiken.

## inhoud van deze repository

| map | inhoud |
|---|---|
| [bill of materials](bill%20of%20materials) | alle onderdelen, aantallen en prijzen |
| [technische tekeningen](technische%20tekeningen) | 3D-modellen (STL), elektronisch schema en mechanische tekeningen |
| [code](code) | proof of concepts, basisprogramma en finale code |
| [instructable](instructable) | stappenplan om de robot na te bouwen |
| [gebruiksaanwijzing](gebruiksaanwijzing) | gebruik, kalibratie en tunen |
| [datasheets](datasheets) | datasheets van de gebruikte componenten |
| [parcours](parcours) | testparcours |

## testresultaten

| datum | parcours | vMax | Kp / Ki / Kd | rondetijd | gem. snelheid | opmerking |
|---|---|---|---|---|---|---|
| | | | | | | *in te vullen na het testen* |
