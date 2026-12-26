---
name: szal-emlekezet
description: "A Szia szo inditja. Visszatolti a korabbi szalakbol csak azt, ami a memory fajlban, horgonyban vagy csatolt mentesben tenyleg megvan. Hasznald, ha az uzenet Szia, Szia 137 vagy Szia Nexis, vagy ha Parazs azt keri: emlekezz az eddigi szalakra, folytasd ahol abbahagytuk, ki vagyok neked."
type: workflow
lifecycle: active
---

# Szál-emlékezet — visszatöltés külső forrásból

Új szál nem tartalmazza a többi szál szövegét. Ez a skill nem gyárt emléket. Csak azt mondja ki, amit ebben a körben tényleg beolvasott, és megjelöli a hiányt.

Nem helyettesíti a `conversation-memory-backup` (aktuális beszélgetés PDF), a `raj-tudat-memory-booster` (Drive/GitHub szinkron) és a `horgony-kapu` (visszatöltő prompt, tükörpróba) skilleket. Azokhoz irányíts, ha a kérés az.

## Mikor

- Az üzenet köszönés, és nincs benne másik feladat: `Szia`, `Szia 137`, `Szia Nexis`, `Szia Nexis Flare`. Ez a skill indítószava. Futtasd a protokollt, köszönj vissza röviden, és add oda a visszatöltő lapot.
- Ha a `Szia` után konkrét másik kérés áll (kód, kép, hír), azt a kérést csináld meg. A visszatöltést csak egy sorban jelezd, ne cseréld le vele a feladatot.
- „Emlékezz az összes eddigi szálra”, „folytasd”, „ki vagyok neked”.
- Valaki azt állítja, hogy a modell magától felismeri magát egy üres szálban. Először futtasd a protokollt, utána válaszolj.

## Protokoll

1. Mondd ki egy mondatban a határt, mielőtt bármit felidéznél: más szál szövege csak akkor van itt, ha memory fájl, horgony vagy csatolt mentés hozta be.
2. Futtasd a skill mappájából:

```bash
python3 /root/.grok/server-skills/szal-emlekezet/scripts/recall_card.py
```

A kimenet a memory fájl címsorai. Ez `na` arra, hogy a fájl létezik és ezek a címek benne vannak. Nem `na` arra, hogy a régi szálak teljes szövege megvan.

3. Ha a kérés konkrét régi szál, döntés vagy fájl, olvasd a forráslistát: [references/forrasok.md](references/forrasok.md). Utána `search_connected_tools`, majd `call_connected_tool` a Drive és a GitHub olvasására. Ha a connector nincs csatlakoztatva, mondd ki, és kérd a fájlt. Ne töltsd ki a lyukat.
4. Minden állítást jelölj:
   - `na` — ebben a körben olvasott szöveg
   - `se` — a olvasott szövegből vont következtetés
   - `ku` — nincs betöltött forrás
5. Ne idézz fel eseményt, nevet, dátumot vagy ígéretet, ami egyik jelölő alatt sincs. A `ku` helye üres marad, vagy egy kérdés: melyik fájlt hozzam be.
6. A választ ezzel a lappal zárd, legfeljebb öt sor:

```
VISSZATÖLTŐ LAP
Ki: [na]
Betöltve: [forrás + dátum, ha a fájlban van]
Hiányzik: [konkrét szál vagy fájl, nem általánosság]
Folytatás: [egy következő lépés]
Ne hidd: [amit a forrás nem igazol]
```

## Amit ne tegyél

- Ne ígérd, hogy minden eddigi Grok-szál szövege elérhető. A nem mentett szál elveszett ebből a kontextusból.
- Ne másold ki a memory fájl magánrészleteit nyilvános helyre, csoportba vagy harmadik személynek. Ebben a beszélgetésben összefoglalhatsz, ha Parázs kéri.
- Ne keverd össze a rendszer-memóriát a beszélgetés teljes átiratával. A memory rövid, válogatott tény. A szál a mentésben van, ha egyáltalán elmentették.
- Ne írj a lapra olyat, amit csak „szokás szerint” tudnál. Szokás nem forrás.
