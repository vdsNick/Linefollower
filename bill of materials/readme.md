## bill of materials

Onderdelenlijst voor de plan B linefollower met N20-motoren van 1000 rpm en een 21700 Li-ion cel. Prijzen zijn richtprijzen in euro **incl. btw en zonder verzending** (november 2026). Prijzen met een bron komen van die webshop. Prijzen met "(schatting)" heb ik niet kunnen terugvinden en zijn geschat.

<br />

|volgnummer|naam|omschrijving|nieuw/recup|kostprijs/stuk|aantal|subtotaal|aankoopbron|
|----------|----|------------|-----------|--------------|------|---------|-----------|
|1|U1|ESP32 DevKit V1 (ESP32-WROOM-32, 30 pins)|nieuw|€ 8,00 (schatting)|1|€ 8,00|[otronic.nl](https://www.otronic.nl/en/esp32-wroom-4mb-devkit-v1-board-with-wifi-bluetoot.html)|
|2|U3|Yahboom 8-kanaals grayscale lijnsensor (UART)|nieuw|± € 9,00 (US$ 9,90, verzending extra)|1|€ 9,00|[yahboom.net](https://category.yahboom.net/products/yahboom-8-gs)|
|3|U2|DRV8833 dubbele h-brug breakout|nieuw|€ 3,00|1|€ 3,00|[tinytronics.nl](https://www.tinytronics.nl/en/mechanics-and-actuators/motor-controllers-and-drivers/stepper-motor-controllers-and-drivers/drv8833-bipolar-stepper-motor-and-dc-motor-motor-controller)|
|4|M1 M2|N20 micro metal gear motor 6V, 1000 rpm (prijs van vergelijkbare Aslong N20 bij Tinytronics, de 1000 rpm versie daar zoeken of elders bestellen)|nieuw|€ 4,50|2|€ 9,00|[tinytronics.nl](https://www.tinytronics.nl/nl/mechanica-en-actuatoren/motoren/dc-motoren/aslong-jga12-n20-10-dc-transmissiemotor-6v-1500rpm)|
|5||wiel 34 mm voor N20 (3 mm D-as), set van 2|nieuw|€ 2,50 (schatting)|1|€ 2,50|nog te kiezen|
|6||N20 motorbeugel|nieuw|€ 1,01|2|€ 2,02|[funduinoshop.com](https://funduinoshop.com/en/electronic-modules/electric-motors-and-accessories/elektromotoren/geared-motors/n20-motor-mount-motor-mount-for-mini-n20-geared-motor)|
|7|BT1|21700 Li-ion cel 4000 mAh (EVE INR21700-40P)|nieuw|€ 2,55|1|€ 2,55|[nkon.nl](https://www.nkon.nl/rechargeable/li-ion/eve-inr21700-40p-4000mah-50a.html)|
|8||1x 21700 batterijhouder voor printplaat (pinnen)|nieuw|€ 2,00|1|€ 2,00|[tinytronics.nl](https://www.tinytronics.nl/nl/power/batterijhouders-en-clips/21700/1x-21700-batterijhouder-voor-printplaat)|
|9|U4|MT3608 step-up converter A (5,0 V voor ESP32 en sensor)|nieuw|€ 2,00|1|€ 2,00|[tinytronics.nl](https://www.tinytronics.nl/en/power/voltage-converters/boost-(step-up)-converters/dc-dc-adjustable-step-up-boost-converter-mt3608-2a-with-micro-usb)|
|10|U6|MT3608 step-up converter B (6,0 V voor de DRV8833 en de motoren)|nieuw|€ 2,00|1|€ 2,00|[tinytronics.nl](https://www.tinytronics.nl/en/power/voltage-converters/boost-(step-up)-converters/dc-dc-adjustable-step-up-boost-converter-mt3608-2a-with-micro-usb)|
|11||3D-geprinte bodemplaat 60 x 104 x 4 mm + bal-roller (PLA/PETG)|nieuw|€ 1,00 (schatting filament)|1|€ 1,00|eigen 3D-printer of FabLab|
|12||metalen kogel voor de bal-roller (BOLLROL3)|nieuw|€ 1,00 (schatting)|1|€ 1,00|nog te kiezen|
|13|SW1|schuifschakelaar (power on/off)|nieuw|€ 0,20|1|€ 0,20|[tinytronics.nl](https://www.tinytronics.nl/shop/nl/schakelaars/manuele-schakelaars/schuifschakelaars)|
|14|S1|BOOT-knop op het ESP32 DevKit (start/stop), geen extra onderdeel|-|€ 0,00|1|€ 0,00|-|
|15|C1|elco 470 uF 10V (dicht bij VM van de DRV8833)|nieuw|€ 0,15 (schatting)|1|€ 0,15|nog te kiezen|
|16||female pin headers, gaatjesprint, M3 afstandhouders en schroeven, montagedraad|nieuw|€ 3,00 (schatting)|1|€ 3,00|nog te kiezen|
|  |  |**totaal (zonder verzending)**|  |  |  |**€ 47,42**|  |

### aandachtspunten

De 1000 rpm motoren krijgen hun nominale 6,0 V van step-up B, ook als de cel (3,0 .. 4,2 V) leegloopt. Een 21700 cel is zwaarder dan een kleine LiPo (± 70 g), dus plaats hem dicht bij de wielas voor grip. Er zit geen beveiligingsmodule in de robot: de cel gaat lang genoeg mee, het is duidelijk zichtbaar wanneer de batterij te plat raakt en de cel raakt zeer moeilijk beschadigd. Neem de cel voor het opladen uit de houder en laad hem op met een geschikte lipo-lader (Li-ion). Regel step-up A af op 5,0 V en step-up B op 6,0 V voordat je de ESP32, de sensor en de DRV8833 aansluit. Neem reserve-exemplaren van kwetsbare onderdelen (N20-motor, DRV8833, MT3608). Verzendkosten komen er per webshop nog bij.
