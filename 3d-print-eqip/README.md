# Curs de Formare Continuă: 3D Print EQIP
## Scenariu Complet pentru Formator — O Zi de Formare (`09:00 – 17:00`)

Acest document este **ghidul unic și scenariul complet** al zilei de formare continuă **3D Print EQIP** (Proiectul „Îmbunătățirea Calității Educației”, MEC / ATIC), destinat **cadrelor didactice din Republica Moldova** fără pregătire tehnică anterioară. Cursul îi poartă pe participanți pas cu pas de la zero: de la contactul direct cu imprimanta 3D, la modele gata făcute și `slicer`, la modelarea propriului obiect în **Tinkercad** și până la aplicabilitatea concretă la ore sau în activități extracurriculare.

---

## 1. Date Generale & Logistică

- **Cod Curs**: `EQIP3D`
- **Grup Țintă**: **7 cadre didactice** din diverse discipline școlare (nivel începător), organizate la **4 posturi de lucru** (3 perechi de câte 2 participanți + 1 post individual)
- **Program**: **`09:00 – 17:00`** (10 min înregistrare + 3 sesiuni active totalizând 6 ore și 20 min + 2 pauze în timpul cărora **toate cele 4 imprimante lucrează**)
- **Echipament Hardware**:
  - **4 imprimante 3D** (**Prusa** sau **Bambu Lab**), câte **1 imprimantă per post**
  - **1 `extruder` Prusa MK3 separat (demontat)** adus de formator pentru demonstrația în mână a schimbării de `nozzle` (imprimantele funcționale din sală nu se demontează)
  - 7 laptopuri cu mouse, 4 role de `filament` PLA și 3–4 piese imprimate 3D reale pentru spargerea gheții
- **Instrumente Software (preponderent gratuite)**: **Printables**, **MakerWorld**, **Thingiverse**, **Cults3D**, `slicer` (**PrusaSlicer** sau **Bambu Studio**), **Tinkercad**, **Meshy AI** și prezentare scurtă de soluții `CAD` avansate

---

## 2. Pregătirea Zilei (Checklist Formator înainte de `09:00`)

- [ ] Cele **4 imprimante 3D** (**Prusa** sau **Bambu Lab**) sunt poziționate stabil pe mese, alimentate la priză și testate rapid.
- [ ] Pe fiecare imprimantă (memorie internă / card SD) este pregătit modelul clasic **3DBenchy** (bărcuța de test) și **verificat din timp să dureze maximum 20–30 minute** (pe **Bambu Lab**, versiunea built-in rapidă durează ~15–20 min; pe **Prusa**, se folosește profil rapid sau se scalează la ~70–75% ca să termine sigur în pauza de cafea).
- [ ] Sunt pregătite **4 role de `filament` PLA** și **3–4 piese imprimate 3D reale** pentru începutul zilei.
- [ ] **`extruder`-ul Prusa MK3 separat** al formatorului este pe masa de demonstrație (împreună cu cheia/instrumentul pentru `nozzle`).
- [ ] Pe laptopurile participanților sunt verificate din timp: conexiunea Wi-Fi, mouse-ul, `slicer`-ul instalat și **pre-configurat pe profilul imprimantei** (**PrusaSlicer** sau **Bambu Studio**) + un fișier `STL` demonstrativ pregătit.
- [ ] Este creată o clasă **Tinkercad Classroom** cu 7 nickname-uri simple (`prof1` – `prof7`) și codul clasei afișat (elimină pierderea de timp cu parolele personale).
- [ ] Sunt pregătite **4 stick-uri USB** (sau un folder Google Drive comun) pentru a reuni rapid cele 2 fișiere `STL` ale fiecărei perechi pe un singur laptop înainte de prânz.
- [ ] Tab-urile de browser ale formatorului sunt pregătite cu cele 5 platforme de modele (**Printables**, **MakerWorld**, **Thingiverse**, **Cults3D**, **Meshy AI**) și o fotografie simplă la îndemână pentru demonstrația rapidă din **Meshy AI**.

---

## 3. Programul Complet al Zilei (`09:00 – 17:00`)

| Interval | Bloc / Sesiune | Durată | Activitate Principală | Statusul celor 4 Imprimante |
| :---: | :--- | :---: | :--- | :--- |
| **09:00 – 09:10** | **Înregistrarea participanților** | 10 min | Primirea celor 7 profesori, așezarea la cele 4 posturi, verificare Wi-Fi. | Pregătite pe mese |
| **09:10 – 09:20** | **1.1 Cunoaștere & obiecte reale** | 10 min | Prezentarea profesorilor, atingerea pieselor 3D, ideea de bază strat cu strat. | Oprite (observare) |
| **09:20 – 09:38** | **1.2 Anatomia imprimantei & siguranță** | 18 min | Recunoașterea pieselor (`extruder`, `stepper`, `nozzle`, axe, platformă) și reguli de siguranță. | Oprite (observare) |
| **09:38 – 09:55** | **1.3 Inspectarea axelor & `filament`** | 17 min | Verificarea axelor și încărcarea efectivă de `filament` pe fiecare imprimantă. | Pornite (preîncălzire + încărcare) |
| **09:55 – 10:10** | **1.4 Schimbarea unui `nozzle`** | 15 min | Demonstrație în mână pe `extruder`-ul MK3 separat al formatorului (trecut din mână în mână). | În așteptare (nu se ating mecanic) |
| **10:10 – 10:30** | **1.5 Lansarea Imprimării #1 (`3DBenchy`)** | 20 min | Pornirea **3DBenchy** la `10:10–10:15` (include ~6–8 min încălzire + calibrare) + verificare strat 1. | **Pornire `3DBenchy` (<= 30 min)** |
| **10:30 – 11:00** | **Pauza de cafea** | 30 min | Pauză pentru participanți. | **Lucrează singure (`3DBenchy`)** |
| **11:00 – 11:15** | **2.1 Scoaterea `3DBenchy` & greșeli** | 15 min | Desprinderea bărcuțelor și analiza greșelilor tipice vizibile direct pe `3DBenchy`. | Finalizate, platforme eliberate |
| **11:15 – 11:35** | **2.2 Introducere în `slicer`** | `import` `STL`, profil imprimantă, orientare, scalare, previzualizare straturi și timp/material. | În așteptare |
| **11:35 – 12:00** | **2.3 Primii pași în `Tinkercad`** | Acomodare cu mouse-ul, camera, planul de lucru și primele forme geometrice. | În așteptare |
| **12:00 – 13:05** | **2.4 Atelier: Plăcuța `70 x 40 mm`** | Modelarea plăcuței cu numele clasei/profesorului + o mică decorațiune -> `export` `STL`. | În așteptare |
| **13:05 – 13:30** | **2.5 `Slicer` & lansarea Imprimării #2** | Ambele plăcuțe ale perechii pe aceeași platformă, captură previzualizare, pornire imprimare. | **Pornire Imprimare #2 (45–55 min)** |
| **13:30 – 14:30** | **Pauza de prânz** | Pauză de masă. | **Lucrează singure (7 plăcuțe proprii)** |
| **14:30 – 14:40** | **3.1 Scoaterea plăcuțelor proprii** | Fiecare profesor își ridică plăcuța `70 x 40 mm`; feedback rapid pe piese. | Finalizate, oprite |
| **14:40 – 15:15** | **3.2 Platforme 3D (5 site-uri) & `CAD`** | Tur unic pe **Printables**, **MakerWorld**, **Thingiverse**, **Cults3D**, **Meshy AI** + harta `CAD` (gratuit vs. cu bani). | Oprite |
| **15:15 – 16:45** | **3.3 Aplicabilitate reală la școală (1h 30m)** | 4 direcții (laborator, merch/trofee, robotică **FLL**/**FTC**, cerc 3D) + atelier **3 idei per profesor** (model/creare, timp imprimare, cost `filament`, impact) și prezentări. | Oprite |
| **16:45 – 17:00** | **3.4 Reflecții, evaluare & concluzii** | Întrebări deschise, pași următori în școală și încheierea formării. | Oprite |

---

## 4. Scenariul Complet Pas cu Pas (Full Script)

### `09:00 – 09:10` | Înregistrarea participanților (10 min)

**Acțiunea formatorului**: Întâmpină cei 7 profesori, îi invită să semneze lista de prezență și să se așeze la cele 4 mese cu imprimante (3 perechi de câte 2 participanți + 1 post individual).

**Ce spune formatorul (deschidere scurtă)**:
*„Bună dimineața și bine ați venit! Astăzi nu facem teorie grea și nu trebuie să fiți ingineri sau informaticieni. Până la ora 17:00, fiecare dintre dumneavoastră va lucra direct cu imprimanta din față, va pregăti modele, își va crea propriul obiect 3D și va pleca acasă cu el imprimat în mână și cu o idee clară de folosit la școală.”*

---

### SESIUNEA 1 (`09:10 – 10:30` — 80 min): Partea tehnică de la zero & lansarea Imprimării #1

#### Pasul 1.1: Cunoaștere & obiecte reale (`09:10 – 09:20`)
- **Runda rapidă de cunoaștere (5 min)**: Fiecare profesor spune numele, școala și disciplina pe care o predă, plus dacă a mai văzut vreodată o imprimantă 3D lucrând.
- **Contactul cu obiectele reale (5 min)**: Formatorul trece din mână în mână 3–4 piese imprimate 3D reale.
- **Ce explică formatorul**:
  *„Priviți atent suprafața obiectului: vedeți acele linii foarte fine? Exact așa lucrează imprimanta 3D. Este, pe scurt, ca un pistol de lipit foarte precis, ghidat de calculator: topește un fir subțire de plastic numit `filament` și așază obiectul **strat cu strat**, de jos în sus, până prinde formă.”*

#### Pasul 1.2: Anatomia imprimantei & reguli de siguranță (`09:20 – 09:38`)
Formatorul invită fiecare pereche să se uite direct la imprimanta din fața sa (**Prusa** sau **Bambu Lab**) și indică pe rând cele 5 elemente de bază (fără jargon suplimentar):
1. **Platforma de imprimare**: placa pe care se construiește și se lipește obiectul (se încălzește în timpul imprimării).
2. **Axele de mișcare (stânga-dreapta, față-spate, sus-jos)**: șinele/tijele pe care se deplasează capul de imprimare și platforma.
3. **Motoarele `stepper`**: motoarele mici care asigură mișcarea precisă pe axe și avansul firului de plastic.
4. **Capul de imprimare (`extruder`)**: mecanismul care prinde firul de `filament`, îl încălzește și îl împinge controlat.
5. **Duza (`nozzle`)**: vârful metalic mic, foarte fierbinte, prin care iese plasticul topit.

**Reguli de siguranță (formatorul subliniază clar pentru lucru cu elevii)**:
*„Sunt trei reguli simple, pe care le spunem mereu și elevilor: nu atingem `nozzle`-ul și platforma când imprimanta e caldă sau lucrează; nu băgăm mâinile printre piesele în mișcare; ținem camera aerisită și știm din prima secundă unde este comanda de oprire (Stop / butonul de alimentare).”*

#### Pasul 1.3: Inspectarea axelor & încărcarea de `filament` (`09:38 – 09:55`)
Fiecare pereche face operațiunile direct pe imprimanta sa, sincron cu formatorul:
1. **Inspectarea axelor (5 min)**:
   - Verificăm vizual ca platforma să fie curată și să nu existe resturi de plastic sau obiecte pe traseul axelor.
   - Din meniul imprimantei, rulăm o mișcare simplă a axelor (sau poziționarea inițială), ascultând ca mișcarea să fie lină și fără blocaje.
2. **Încărcarea de `filament` (12 min)**:
   - Formatorul arată cum se taie capătul firului de `filament` curat (drept sau ușor oblic) și cum se ține firul ca să nu se încurce pe rolă.
   - Din meniul imprimantei, fiecare pereche selectează încărcarea de `filament` (**Load Filament**) pentru material **PLA**.
   - Imprimanta se încălzește, participanții introduc firul până când `extruder`-ul îl prinde și urmăresc cum iese un fir curat și uniform prin `nozzle`.
   - Formatorul arată scurt și unde este comanda de descărcare (**Unload Filament**), pentru atunci când vor schimba culoarea la școală.

#### Pasul 1.4: Schimbarea unui `nozzle` — demonstrație în mână (`09:55 – 10:10`)
> **Atenție formator**: Nu atingem și nu demontăm cele 4 imprimante funcționale din sală. Toată demonstrația se face exclusiv pe **`extruder`-ul Prusa MK3 separat**, menținând ritmul alert (15 min) ca să pornim `3DBenchy` la `10:10 – 10:15`.

- **Ce spune și arată formatorul**:
  *„Una dintre cele mai frecvente întrebări ale profesorilor este: «Dar dacă se înfundă vârful imprimantei, ce facem?» Ca să nu stricăm imprimantele de lucru, am adus un `extruder` complet de **Prusa MK3** pe care îl putem vedea direct în mână.”*
- Formatorul trece `extruder`-ul MK3 pe la participanți în timp ce explică, arată cum stă prins `nozzle`-ul și demonstrează pas cu pas procedura sigură de demontare și montare.
- Explică pe scurt când apare nevoia de schimbare (înfundare persistentă, uzură sau dorința unui detaliu mai fin) și menționează că pe modelele mai noi (**Bambu Lab** sau generații noi **Prusa**) prinderea este chiar mai simplă decât varianta clasică cu cheie.

#### Pasul 1.5: Lansarea Imprimării #1 (`3DBenchy`) înainte de pauza de cafea (`10:10 – 10:30`)
- **Notă de timp**: Încălzirea și calibrarea automată a imprimantei durează ~6–8 minute înainte să înceapă efectiv primul strat — de aceea apăsăm **Print** cel târziu la **`10:15`**, ca toate 4 bărcuțele să fie gata confortabil până la `10:55`.
- **Ce spune formatorul**:
  *„Nu vrem să pierdem pauza de cafea degeaba — punem imprimantele la treabă cât bem cafeaua! Pe fiecare imprimantă avem pregătit cel mai celebru model de test din lumea imprimării 3D: bărcuța **3DBenchy** (calibrată să termine în 20–30 de minute). Este un suvenir simpatic și, în același timp, ne arată imediat cum se descurcă imprimanta cu curbe, ferestre și detalii mici.”*
- Fiecare pereche selectează fișierul **3DBenchy** direct de pe ecranul imprimantei și apasă **Print**.
- Rămânem 3–5 minute lângă imprimante să urmărim **primul strat** (verificăm că plasticul aderă curat pe platformă). Când toate 4 merg bine, declarăm pauza de cafea.

---

### `10:30 – 11:00` | Pauza de cafea (30 min)

> **Logistica pauzei**: Toate cele 4 imprimante imprimă **3DBenchy**. Formatorul aruncă o privire rapidă la mijlocul pauzei ca să se asigure că totul decurge lin și se finalizează până la `11:00`.

---

### SESIUNEA 2 (`11:00 – 13:30` — 150 min): `Slicer`, `Tinkercad` & lansarea Imprimării #2

#### Pasul 2.1: Scoaterea `3DBenchy` & greșeli frecvente (`11:00 – 11:15`)
- Fiecare pereche desprinde cu grijă bărcuța **3DBenchy** de pe platformă (îndoind ușor placa flexibilă, fără cuțite sau obiecte ascuțite).
- Formatorul strânge atenția grupului și folosește bărcuțele abia imprimate pentru a arăta concret **4 lucruri esențiale de verificat la orice imprimare**:
  1. **Primul strat / aderența (talpa bărcuței)**: întoarcem bărcuța și ne uităm la textul de dedesubt — dacă este lizibil și plat, aderența a fost bună; dacă colțurile s-au ridicat, platforma a fost murdară sau calibrarea nu a fost optimă.
  2. **Zonele suspendate (arcul ușii și acoperișul cabinei)**: vedem cum imprimanta a reușit să închidă ferestrele și ușa fără suport dedesubt și discutăm de ce piesele complet „în aer” nu pot fi imprimate fără sprijin.
  3. **Straturile și firele subțiri (prova curbată și stâlpii cabinei)**: observăm liniile fine normale ale imprimării 3D și verificăm dacă au apărut fire subțiri între stâlpi și coșul de fum.
  4. **Încurcarea de `filament`**: reamintim regula de aur să nu lăsăm niciodată capătul rolei liber când schimbăm `filament`-ul.

#### Pasul 2.2: Introducere practică în `slicer` (`11:15 – 11:35`)
**Ce spune formatorul**:
*„Între modelul 3D de pe calculator și imprimanta de pe masă există un singur program esențial: **`slicer`-ul** — el «taie» obiectul în straturi subțiri și îi spune imprimantei exact cum să se miște.”*

- Participanții deschid `slicer`-ul gratuit (**PrusaSlicer** sau **Bambu Studio**) și confirmă imprimanta și materialul **PLA**.
- Folosind un fișier `STL` demonstrativ pregătit de formator, exersăm împreună cele 4 operațiuni esențiale:
  - **`import`** fișier `STL` pe platformă;
  - **Poziționare și orientare**: cum așezăm modelul pe fața cea mai plată, lipit jos pe platformă;
  - **Redimensionare (scalare)**: verificarea mărimii reale în milimetri;
  - **Previzualizare (Slice -> Preview)**: derulăm straturile și citim **timpul estimat** și **consumul de `filament`** (în grame).

#### Pasul 2.3: Acomodarea cu `Tinkercad` (`11:35 – 12:00`)
- **Tranziție**: *„Acum că știm cum pregătim un fișier pentru imprimantă, hai să creăm chiar noi primul obiect 3D. Folosim **Tinkercad** — 100% gratuit, direct în browser, fără instalare, perfect atât pentru profesori, cât și pentru elevi.”*
- Toți cei 7 profesori deschid **tinkercad.com** și intră rapid (în 1 minut) prin **Tinkercad Classroom** cu codul clasei și nickname-ul alocat (`prof1` – `prof7`), apoi creează un proiect nou 3D.
- **Încălzire de 15 minute cu mouse-ul**:
  - Click dreapta + mișcare = rotirea camerei;
  - Rotița mouse-ului = zoom (și apăsare pe rotiță = mutarea imaginii);
  - Tragem 2 forme pe planul de lucru, le mutăm, le redimensionăm și le ștergem ca să dispară orice teamă de interfață.

#### Pasul 2.4: Atelier practic în `Tinkercad` — Plăcuța personalizată `70 x 40 mm` (`12:00 – 13:05`)
**Ce spune formatorul**:
*„Vom crea ceva pe care chiar îl puteți pune mâine pe ușa cabinetului sau pe catedră: o **plăcuță personalizată de `7 x 4 cm` (`70 x 40 mm`)** cu numele clasei sau al dumneavoastră și o mică decorațiune. Și vestea bună: o imprimăm chiar în pauza de prânz!”*

Formatorul demonstrează câte un pas (3–5 min), apoi trece pe la mese pentru sprijin individual:
1. **Pas 1 — Baza (`70 x 40 mm`)**: Tragem o cutie (Box) pe planul de lucru -> setăm lungimea `70 mm`, lățimea `40 mm` și înălțimea **`2 mm`** (suficient de solidă și reduce timpul de imprimare cu ~30%; opțional rotunjim ușor marginile).
2. **Pas 2 — Textul în relief**: Tragem forma **Text** -> scriem numele clasei/cabinetului sau numele profesorului -> redimensionăm ca să încapă curat pe plăcuță -> setăm înălțimea totală la **`3.5 mm`** (va ieși **`1.5 mm`** în relief deasupra bazei de `2 mm`).
3. **Pas 3 — O mică decorațiune**: Fiecare profesor adaugă un simbol mic din formele **Tinkercad** (stea, inimă, ramă, simbol geometric sau un element legat de disciplina sa), tot la înălțimea de **`3.5 mm`**. Opțional: un cilindru de tip *Hole* (gol) într-un colț sau două, dacă vor să o agațe.
4. **Pas 4 — Aliniere, grupare și `export` `STL`**: Selectăm toate elementele -> folosim unealta de **aliniere** pentru centrare -> apăsăm **Group** (toate devin o singură piesă solidă) -> apăsăm **Export** -> **`STL`**.

#### Pasul 2.5: Pregătire în `slicer` & lansarea Imprimării #2 (`13:05 – 13:30`)
- Fiecare pereche reunește rapid **ambele fișiere `STL`** pe un singur laptop (folosind stick-ul USB sau folderul Drive comun) și le importă în `slicer` pe **aceeași platformă** (iar postul individual importă propria plăcuță). Astfel, toți cei 7 profesori își vor primi piesa fizică după prânz!
- Verificăm împreună 3 puncte:
  1. Plăcuțele stau plat pe platformă și au dimensiunea `70 x 40 mm` (grosime totală `3.5 mm`).
  2. În previzualizare, textul și decorațiunea se disting clar.
  3. Timpul total estimat pentru cele 2 plăcuțe este de **35–45 minute** (lăsând marjă confortabilă în ora de prânz, inclusiv pentru calibrarea inițială).
- Fiecare participant salvează o captură de ecran cu previzualizarea din `slicer`.
- **Pornim toate cele 4 imprimante**, verificăm împreună primul strat și mergem la **Pauza de prânz (`13:30 – 14:30`)**.

---

### `13:30 – 14:30` | Pauza de prânz (60 min)

> **Logistica pauzei**: Toate cele 4 imprimante imprimă cele **7 plăcuțe personalizate de `70 x 40 mm`**. Formatorul verifică la 14:20 că imprimările s-au încheiat.

---

### SESIUNEA 3 (`14:30 – 17:00` — 150 min): Platforme 3D, harta `CAD`, aplicabilitate extinsă la școală (1h 30m) și concluzii

#### Pasul 3.1: Scoaterea plăcuțelor proprii & analiză rapidă (`14:30 – 14:40`)
- Fiecare profesor își desprinde propria plăcuță `70 x 40 mm` de pe platformă.
- Schimb rapid de impresii: cât de lizibil este textul în relief, cum a ieșit decorațiunea și cât de solidă este piesa.

#### Pasul 3.2: Turul celor 5 platforme de modele 3D & harta `CAD` (`14:40 – 15:15`)
> **Notă de ritm**: Pentru a păstra blocul în 35 de minute, formatorul face **turul ghidat pe proiector** (~5 min per platformă), iar profesorii urmăresc și notează — navigarea individuală pe laptopuri urmează imediat în Pasul 3.3 Partea B.

**Ce spune formatorul**:
*„Nu trebuie să modelați totul de la zero — 80% din materialele utile pentru școală există deja online. Hai să intrăm pe rând pe cele 5 mari platforme, să vedem ce este gratuit, ce este cu bani și care este specificul fiecăreia.”*

1. **Cele 5 platforme de modele 3D (`14:40 – 15:05`)**:

| Platformă | Gratuit / Cu bani | Specificul platformei & cum o folosim |
| :--- | :--- | :--- |
| **Printables** (`printables.com`) | **Gratuit** (majoritatea modelelor; abonamente opționale de creatori) | Platforma creată de **Prusa**. Interfață curată, categorii și concursuri tematice; secțiunea *Makes* (poze reale de la utilizatori care au imprimat deja modelul) îți confirmă rapid că piesa iese bine. |
| **MakerWorld** (`makerworld.com`) | **Gratuit** | Platforma creată de **Bambu Lab**. Punctul forte: integrare directă cu `Bambu Studio` — deschizi direct profilul gata pregătit și evaluat de comunitate, nu doar un `STL` brut. |
| **Thingiverse** (`thingiverse.com`) | **100% Gratuit** | Cea mai veche și uriașă arhivă gratuită. Interfață mai simplă, dar foarte bogată în modele educaționale clasice (geometrie, fizică, chimie, laborator, piese didactice). |
| **Cults3D** (`cults3d.com`) | **Gratuit + Cu bani** (modele plătite ~\$1 – \$15 / model) | Comunitate de designeri independenți: oferă multe modele plătite unice, detaliate sau artistice (trofee, figurine, modele anatomice/istorice elaborate, cadouri) care nu se găsesc pe platformele gratuite. |
| **Meshy AI** (`meshy.ai`) | **Plan gratuit limitat + Plătit** (~\$16 – \$20 / lună) | Generator AI: intrăm pe site și vedem cât de ușor, plătind un abonament, poți încărca o simplă fotografie și genera rapid un model 3D creativ (fără a intra în detalii tehnice). |

2. **Harta rapidă a programelor `CAD` — Gratuit vs. Plătit (`15:05 – 15:15`)**:

| Program | Nivel | Varianta Gratuită | Varianta Plătită (Orientativ) | La ce este util |
| :--- | :--- | :--- | :--- | :--- |
| **Tinkercad** | Începător | 100% Gratuit (în browser) | — | Primii pași pentru profesori și elevi |
| **Blender** | Avansat | 100% Gratuit | — | Forme artistice, sculptură digitală |
| **Autodesk Fusion** | Avansat | Gratuit pentru educație / personal | ~\$680 / an (comercial) | Piese tehnice exacte, proiecte STEM / robotică |
| **Onshape** | Avansat | Gratuit pentru educație (în browser) | ~\$1.500 / an (Standard) | Proiectare tehnică colaborativă |
| **Shapr3D** | Intermediar | Versiune gratuită limitată | ~\$38 / lună (gratuit educațional) | Modelare rapidă pe laptop sau tabletă |

#### Pasul 3.3: Aplicabilitate reală la școală — 4 direcții concrete, atelier practic & prezentări (`15:15 – 16:45` — 1h 30m)
**Partea A — Cele 4 mari direcții de aplicabilitate în școală (`15:15 – 15:40`, 25 min)**:
Formatorul prezintă și discută cu profesorii patru moduri reale prin care imprimanta 3D aduce valoare imediată în școală:
1. **Exemple pentru laboratorul școlar & disciplinele de bază**:
   - Piese și suporturi pentru laboratorul de fizică, chimie sau biologie (suporturi de eprubete, cleme, modele de celule/molecule, pârghii, rotițe).
   - Materiale didactice reutilizabile: corpuri geometrice și fracții tactile la matematică, hărți în relief la geografie, repere istorice, jetoane cu litere pentru clasele primare.
2. **Merch personalizat și materiale pentru evenimentele școlii**:
   - Brelocuri personalizate cu numele sau logo-ul școlii pentru oaspeți, absolvenți sau zilele porților deschise.
   - **Trofee, medalii și insigne** imprimate 3D pentru concursuri școlare, olimpiade, competiții sportive sau festivaluri.
3. **Aplicabilitate în robotică și proiecte STEM (`FLL`, `FTC` și alte proiecte)**:
   - Dacă școala dorește să deschidă o echipă de **FLL (*FIRST LEGO League*)**, **FTC (*FIRST Tech Challenge*)** sau alte proiecte de robotică/electronică, imprimanta 3D devine piesa centrală a atelierului: suporturi pentru senzori și motoare, adaptoare custom, carcase pentru plăci electronice, mecanisme de prindere sau piese de antrenament.
4. **Activitate extracurriculară: Cerc de modelare și imprimare 3D**:
   - Posibilitatea de a lansa în școală un **cerc extracurricular de modelare și imprimare 3D** pentru elevi (folosind **Tinkercad** gratuit, fără costuri de software): elevii învață pas cu pas să proiecteze obiecte reale, lucrează pe echipe și imprimă soluții utile chiar pentru școala lor (organizatoare, etichete de cabinete, piese de laborator, premii).
- *Sfat realist*: Nu trebuie să imprimați 30 de piese într-o lecție de 45 de minute — elevii pot lucra digital în **Tinkercad**, pe grupe (4–5 piese), sau profesorul poate imprima materiale durabile pentru laborator și evenimente.

**Modelul Formatorului — 3 Exemple Reale Implementate (înainte de sarcina profesorilor)**:
Înainte de a lansa atelierul, formatorul prezintă pe scurt 3 exemple reale pe care le-a implementat deja în practică, pentru a arăta concret cât de simplu și util poate fi impactul:
1. **Lecție interactivă (Biologie / Științe)**: Am imprimat mini-modele de **plămâni umani** pentru a transforma lecția într-o activitate interactivă și tactilă pentru copii.
2. **Organizarea clasei / laboratorului**: Aveam laptopurile dezorganizate pe rafturi, așa că am imprimat **suporturi verticale pentru laptopuri** care le țin ordonate și în siguranță.
3. **Competiție și evenimente**: Pentru o competiție mare de robotică, am proiectat și imprimat **trofee personalizate cu branding-ul evenimentului**.

**Partea B — Atelier practic: „3 Idei pentru Rolul Meu în Școală” (`15:40 – 16:10`, 30 min)**:
Fiecare profesor are propriul rol în școală (fizică, biologie, limba română, informatică, proiecte extracurriculare sau organizare de evenimente). În acest atelier practic, **fiecare dintre cei 7 participanți propune 3 idei concrete** de aplicare a imprimării 3D pentru rolul său din școală. Pentru fiecare dintre cele 3 idei, profesorul cercetează și analizează:
1. **Modelul 3D**: găsește un model existent pe platformele explorate (**Printables**, **MakerWorld**, **Thingiverse**, **Cults3D**) **SAU** descrie scurt cum l-ar crea (în **Tinkercad**, alt program `CAD` sau **Meshy AI**).
2. **Timpul de imprimare & costul în `filament`**: pentru **cel puțin 1 dintre cele 3 idei**, profesorul descarcă modelul și îl verifică direct în `slicer` pentru a obține timpul exact și gramajul de `filament` (calculând costul orientativ: 1 kg PLA ≈ ~350 – 450 MDL / ~\$20, deci 20 g costă doar câțiva lei); pentru celelalte 2 idei face o estimare rapidă.
3. **Impactul în școală**: ce problemă rezolvă sau cum îmbunătățește concret ora, laboratorul, evenimentul ori implicarea elevilor.

**Partea C — Prezentări scurte & schimb de idei (`16:10 – 16:45`, 35 min — cronometru lejer ~4 min per participant)**:
- Fiecare dintre cei **7 profesori** prezintă colegilor:
  1. Plăcuța fizică de `70 x 40 mm` imprimată astăzi.
  2. Cele **3 idei proprii** (modelul găsit sau modul de creare, timpul de imprimare, costul estimat în `filament` și impactul așteptat în școală).
- Colegii și formatorul oferă idei rapide de îmbunătățire sau colaborare între discipline.

#### Pasul 3.4: Reflecții, evaluare & concluzii (`16:45 – 17:00`, 15 min)
- **Runda de reflecție finală**: Fiecare profesor spune într-o frază care dintre cele 4 direcții (laborator, merch/trofee, robotică, cerc 3D) îi pare cea mai atractivă pentru școala sa și care va fi primul pas concret.
- **Întrebări deschise** (imprimantă, `filament`, `slicer`, platforme sau organizarea unui cerc).
- Mulțumiri, felicitări și încheierea zilei de formare (`17:00`).

---

## 5. Reguli pentru Agenți AI

Regulile specifice acestui curs sunt definite în `AGENTS.md` din acest director.
