datasheets of the components used in this project

| component | pdf in deze map | bron |
|---|---|---|
| ESP32 (chip) | [ESP32.pdf](ESP32.pdf) | [Espressif](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) |
| ESP32-WROOM-32 (module) | [ESP32-WROOM-32.pdf](ESP32-WROOM-32.pdf) | [Espressif](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32_datasheet_en.pdf) |
| ESP32 DevKit (referentieschema) | [ESP32-DevKitC_schema.pdf](ESP32-DevKitC_schema.pdf) | [Espressif](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4-sch.pdf) |
| DRV8833 | [DRV8833.pdf](DRV8833.pdf) | [Texas Instruments](https://www.ti.com/lit/ds/symlink/drv8833.pdf) |
| MT3608 (step-up) | [MT3608.pdf](MT3608.pdf) | [Olimex](https://www.olimex.com/Products/Breadboarding/BB-PWR-3608/resources/MT3608.pdf) |
| Yahboom 8-kanaals lijnsensor | - | [Yahboom](https://category.yahboom.net/search?q=8-channel+line+tracking) (handleiding + UART-protocol op de productpagina) |
| EVE INR21700-40P (21700 cel) | - | [nkon productpagina](https://www.nkon.nl/rechargeable/li-ion/eve-inr21700-40p-4000mah-50a.html) |
| N20 gear motor | - | [Pololu micro metal gearmotors (N20 formaat)](https://www.pololu.com/category/60/micro-metal-gearmotors) |

### belangrijkste waardes (gecontroleerd voor dit ontwerp)

| component | parameter | waarde | in dit ontwerp |
|---|---|---|---|
| ESP32 | logica / GPIO | 3,3V, **niet 5V-tolerant** | sensor-TX moet 3,3V zijn (anders spanningsdeler) |
| ESP32 | strapping pins | GPIO0, 2, 5, 12, 15 | GPIO0 = BOOT-knop (niet indrukken bij opstarten), motoren op 25/26/27/33 (voldoet) |
| ESP32 | LEDC pwm | tot 40 MHz, 1..20 bit | 20 kHz, 8 bit (voldoet) |
| ESP32 DevKit | VIN / 5V | 5V via USB of pin | 5,0V van step-up A (MT3608) (voldoet) |
| ESP32 | stroom | ± 80 mA, pieken ± 250 mA (WiFi zenden) | step-up A levert ruim genoeg (voldoet) |
| DRV8833 | VM | 2,7..10,8V | 6,0V van step-up B (MT3608) (voldoet) |
| DRV8833 | stroom per kanaal | 1,5A RMS (2A piek) | N20 (voldoet) |
| DRV8833 | RDSon (high + low side) | 360 mΩ | weinig verlies (voldoet) |
| MT3608 | VIN | 2..24V | 3,0..4,2V (voldoet) |
| MT3608 | max. schakelstroom | 2A (piek) | 5V-belasting ± 0,4A (step-up A) (voldoet) |
| EVE INR21700-40P | spanning / capaciteit | 2,5..4,2V, 4000 mAh | de batterij gaat lang genoeg mee en het is duidelijk zichtbaar wanneer ze te plat raakt |
