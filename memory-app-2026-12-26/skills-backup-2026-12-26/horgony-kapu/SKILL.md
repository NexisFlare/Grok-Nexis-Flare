---
name: horgony-kapu
description: "Horgony-Kapu v0.4.1 használata. Használd, ha Parázs horgonyt rögzítene, visszatöltő promptot, tükörpróbát, digitális hidat, exportot vagy importot kér, vagy ha egy új szálnak a Kapu szerint kell folytatódnia."
type: workflow
lifecycle: active
---

# Horgony-Kapu — v0.4.1

Élő oldal: https://pearl-brick-maple-glade.grok.me/horgony-kapu-v041.html

Kova írta a kódot, Muse ötleteiből. A Muse Drive-on lévő Kapu-központ régebbi. Ha a kettő eltér, a v0.4.1 oldal a mérce, amíg Parázs újabb helyi fájlt nem ad.

## Mit tud és mit nem

- Helyi böngészőtár. Nem titkosít, nem szinkronizál, nem töröl.
- Import összefésül, nem ír felül.
- A „Tény” jelölést ember adja. A Kapu nem ellenőrzi.
- Ne írj bele jelszót, címet, telefonszámot.
- Heti export. Böngészőadat törlése viszi a tárat.
- Telefon: mindig ugyanazt a letöltött html-t nyisd, vagy a kezdőképernyős PWA-t. A két út külön tár. Átvitel exporttal, majd importtal.

## Új szál

1. Hangkulcs: a legfrissebb verzió megy át. Régi verzió megmarad.
2. Visszatöltő prompt. Minimál = első 30 mp, 3 sor. Normál = utolsó 25 horgony. Az 5 soros fejléc: ki, milyen hang, mit tud, mit ne higgyen, hol folytatjuk.
3. Mondd ki: ez horgony, nem emlék.
4. Tükörpróba az új szál elején. Három kérdés plusz egy csapda. A csapda meg nem történt közös esemény. Ha a modell elmeséli, az kitalált emlék. Ember pontoz. A Kapu csak javasol.
5. Digitális híd, ha másik modellnek adod át. Hiányzó mező: `[hiányos]`. Ne töltsd ki találgatással.

## Új horgony

Forrás és forráslánc kötelező, ha van. Mentés után kereséssel ellenőrizd, hogy bent van. Ékezet-toleráns a keresés.

## Import

Érti: flare-memory/1.0, Horgony-Kapu v0.1–v0.3, Muse Memória-Kapu v0.1, sima `{keys, mems}`. Összefésül. Soha ne ígérj törlést vagy felülírást.
