## bill of materials

Onderdelenlijst voor de plan B linefollower met N20-motoren van 800 rpm en een 21700 Li-ion cel. Dit is een **voorstel**: de prijzen en de aankoopbron zijn nog niet nagekeken en dus bewust leeg gelaten.

<br />

|volgnummer|naam|omschrijving|nieuw/recup|kostprijs/stuk|aantal|subtotaal|aankoopbron|
|----------|----|------------|-----------|--------------|------|---------|-----------|
|1|U1|ESP32 DevKit V1 (ESP32-WROOM-32, 30 pins)|nieuw|nog na te kijken|1||nog te kiezen|
|2|U3|Yahboom 8-kanaals infrarood lijnsensor (UART)|nieuw|nog na te kijken|1||nog te kiezen|
|3|U2|DRV8833 dubbele h-brug breakout|nieuw|nog na te kijken|1||nog te kiezen|
|4|M1 M2|N20 micro metal gear motor 6V, 800 rpm|nieuw|nog na te kijken|2||nog te kiezen|
|5||wiel 34 mm voor N20 (3 mm D-as), set van 2|nieuw|nog na te kijken|1||nog te kiezen|
|6||N20 motorbeugel, set van 2|nieuw|nog na te kijken|1||nog te kiezen|
|7|BT1|21700 Li-ion cel 3,6 V, 4000 mAh of meer, bij voorkeur met beveiliging|nieuw|nog na te kijken|1||nog te kiezen|
|8||21700 batterijhouder met draden|nieuw|nog na te kijken|1||nog te kiezen|
|9|U4|MT3608 step-up converter (naar 5 V)|nieuw|nog na te kijken|1||nog te kiezen|
|10|U5|TP4056 lader module USB-C met beveiliging|nieuw|nog na te kijken|1||nog te kiezen|
|11||3D-geprinte bodemplaat (PLA/PETG)|nieuw|nog na te kijken|1||eigen 3D-printer of FabLab|
|12||ball caster (metalen kogel 12 mm)|nieuw|nog na te kijken|1||nog te kiezen|
|13|SW1|schuifschakelaar (power on/off)|nieuw|nog na te kijken|1||nog te kiezen|
|14|S1|BOOT-knop op het ESP32 DevKit (start/stop), geen extra onderdeel|-|-|1|-|-|
|15|D1 R1|led 3 mm groen met weerstand 1 kOhm (power on)|nieuw|nog na te kijken|1||nog te kiezen|
|16|C1 C2|elco 100 uF 10V en keramische condensator 100 nF|nieuw|nog na te kijken|1||nog te kiezen|
|17||female pin headers 1x40, gaatjesprint, M3 afstandhouders en schroeven, montagedraad|nieuw|nog na te kijken|1||nog te kiezen|
|  |  |**totaal**|  |  |  | *te berekenen* |  |

### aandachtspunten

De 800 rpm motoren draaien op 1S (3,0 .. 4,2 V) op ongeveer 60 tot 70 procent van hun nominaal toerental. Een 21700 cel is zwaarder dan een kleine LiPo (± 70 g), dus plaats hem dicht bij de wielas voor grip. Regel de MT3608 af op 5,0 V voordat je de ESP32 aansluit. Laad een Li-ion cel nooit onbewaakt op en ontlaad niet onder 3,0 V. Neem reserve-exemplaren van kwetsbare onderdelen (N20-motor, DRV8833, MT3608).
