## bill of materials

Onderdelenlijst voor de plan B linefollower met N20-motoren van 800 rpm en een 21700 Li-ion cel. Prijzen zijn richtprijzen in euro **incl. btw en zonder verzending** (november 2026). Prijzen met een bron komen van die webshop. Prijzen met "(schatting)" heb ik niet kunnen terugvinden en zijn geschat.

<br />

|volgnummer|naam|omschrijving|nieuw/recup|kostprijs/stuk|aantal|subtotaal|aankoopbron|
|----------|----|------------|-----------|--------------|------|---------|-----------|
|1|U1|ESP32 DevKit V1 (ESP32-WROOM-32, 30 pins)|nieuw|€ 8,00 (schatting)|1|€ 8,00|[otronic.nl](https://www.otronic.nl/en/esp32-wroom-4mb-devkit-v1-board-with-wifi-bluetoot.html)|
|2|U3|Yahboom 8-kanaals grayscale lijnsensor (UART)|nieuw|± € 9,00 (US$ 9,90, verzending extra)|1|€ 9,00|[yahboom.net](https://category.yahboom.net/products/yahboom-8-gs)|
|3|U2|DRV8833 dubbele h-brug breakout|nieuw|€ 3,00|1|€ 3,00|[tinytronics.nl](https://www.tinytronics.nl/en/mechanics-and-actuators/motor-controllers-and-drivers/stepper-motor-controllers-and-drivers/drv8833-bipolar-stepper-motor-and-dc-motor-motor-controller)|
|4|M1 M2|N20 micro metal gear motor 6V, 800 rpm (prijs van vergelijkbare Aslong N20 bij Tinytronics, de 800 rpm versie daar zoeken of elders bestellen)|nieuw|€ 4,50|2|€ 9,00|[tinytronics.nl](https://www.tinytronics.nl/nl/mechanica-en-actuatoren/motoren/dc-motoren/aslong-jga12-n20-10-dc-transmissiemotor-6v-1500rpm)|
|5||wiel 34 mm voor N20 (3 mm D-as), set van 2|nieuw|€ 2,50 (schatting)|1|€ 2,50|nog te kiezen|
|6||N20 motorbeugel|nieuw|€ 1,01|2|€ 2,02|[funduinoshop.com](https://funduinoshop.com/en/electronic-modules/electric-motors-and-accessories/elektromotoren/geared-motors/n20-motor-mount-motor-mount-for-mini-n20-geared-motor)|
|7|BT1|21700 Li-ion cel 4000 mAh zonder beveiliging (EVE INR21700-40P)|nieuw|€ 2,55|1|€ 2,55|[nkon.nl](https://www.nkon.nl/rechargeable/li-ion/eve-inr21700-40p-4000mah-50a.html)|
|8||1x 21700 batterijhouder voor printplaat (pinnen, alleen voor cellen zonder beveiliging)|nieuw|€ 2,00|1|€ 2,00|[tinytronics.nl](https://www.tinytronics.nl/nl/power/batterijhouders-en-clips/21700/1x-21700-batterijhouder-voor-printplaat)|
|9|U4|MT3608 step-up converter (naar 5 V)|nieuw|€ 2,00|1|€ 2,00|[tinytronics.nl](https://www.tinytronics.nl/en/power/voltage-converters/boost-(step-up)-converters/dc-dc-adjustable-step-up-boost-converter-mt3608-2a-with-micro-usb)|
|10|U5|TP4056 USB-C Li-ion lader 1A met protection circuit|nieuw|€ 2,50|1|€ 2,50|[tinytronics.nl](https://www.tinytronics.nl/nl/power/bms-en-laders/li-ion-en-li-po/met-protectiecircuit/tp4056-usb-c-li-ion-lader-1a-met-li-ion-protection-circuit)|
|11||3D-geprinte bodemplaat 60 x 104 x 4 mm + bal-roller (PLA/PETG)|nieuw|€ 1,00 (schatting filament)|1|€ 1,00|eigen 3D-printer of FabLab|
|12||metalen kogel voor de bal-roller (BOLLROL3)|nieuw|€ 1,00 (schatting)|1|€ 1,00|nog te kiezen|
|13|SW1|schuifschakelaar (power on/off)|nieuw|€ 0,20|1|€ 0,20|[tinytronics.nl](https://www.tinytronics.nl/shop/nl/schakelaars/manuele-schakelaars/schuifschakelaars)|
|14|S1|BOOT-knop op het ESP32 DevKit (start/stop), geen extra onderdeel|-|€ 0,00|1|€ 0,00|-|
|15|D1 R1|led 3 mm groen met weerstand 1 kOhm (power on)|nieuw|€ 0,10 (schatting)|1|€ 0,10|nog te kiezen|
|16|C1 C2|elco 100 uF 10V en keramische condensator 100 nF|nieuw|€ 0,15 (schatting)|1|€ 0,15|nog te kiezen|
|17||female pin headers, gaatjesprint, M3 afstandhouders en schroeven, montagedraad|nieuw|€ 3,00 (schatting)|1|€ 3,00|nog te kiezen|
|  |  |**totaal (zonder verzending)**|  |  |  |**€ 48,02**|  |

### aandachtspunten

De 800 rpm motoren draaien op 1S (3,0 .. 4,2 V) op ongeveer 60 tot 70 procent van hun nominaal toerental. De batterijhouder van Tinytronics past alleen bij een cel zonder beveiliging, de bescherming zit in de TP4056 module. Een 21700 cel is zwaarder dan een kleine LiPo (± 70 g), dus plaats hem dicht bij de wielas voor grip. Regel de MT3608 af op 5,0 V voordat je de ESP32 aansluit. Laad een Li-ion cel nooit onbewaakt op en ontlaad niet onder 3,0 V. Neem reserve-exemplaren van kwetsbare onderdelen (N20-motor, DRV8833, MT3608). Verzendkosten komen er per webshop nog bij.
