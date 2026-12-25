# Lecția 14 [3DS2.14]: Fabrica de Jucării – Finalizarea Setului de Șah Magnetic (Cal, Regină, Rege & Lăcașuri Magneți) + Marea Recapitulare Kahoot

## 1. Informații Generale despre Lecție & Întrebări Esențiale

- **Cod Lecție**: `3DS2.14`
- **Grupa de Vârstă**: 10–12 ani (Nivel Start)
- **Durata Totală**: 120 minute (2 ore didactice)
- **Modulul**: Modulul 2 – Fabrica de Jucării
- **Proiectul Practic**: **Setul de Șah Magnetic 3D – Partea 2 (Cal, Regină, Rege & Lăcașuri pentru Magneți `6 x 2 mm`)** – finalizăm cele 6 tipuri de piese ale setului nostru complet de șah lucrând la **scară mărită (5×)** în Tinkercad pe șablonul extins al profesorului (`3DS2.14`). Elevii modelează **Calul** (bază `70 mm` prin `Revolve` + cap de cal 2D extrudat, deoarece este singura piesă nesimetrică), **Regina** (bază `80 mm` prin `Revolve` + coroană sculptată cu cilindri radiali `Hole` și bilă centrală în vârf), apoi acceptă provocarea independentă pe zona marcată **`loc pentru rege`** (bază `80 mm` -> cea mai înaltă piesă din set, cu crucea regală în vârf). La final, fiecare piesă primește în bază lăcașul standard **`GAURA MAgnet`** (`31.5 x 11 mm` în Tinkercad), astfel încât la scalarea de **20%** în Bambu Studio (`12 mm` Pion, `14 mm` Turn/Nebun/Cal, `16 mm` Regină/Rege) să obținem un lăcaș precis de **`6.3 x 2.2 mm`** pentru magneți neodim **`6 x 2 mm`** (iar magneții mai mici pot fi lipiți ușor în interior).
- **Întrebări Esențiale**:
  1. *Ce detalii vizuale din silueta Reginei și a Regelui le fac ușor de recunoscut pe tablă și cum le transformăm în forme 3D?*
  2. *Cum au apărut seturile de șah magnetic de călătorie și de ce sunt atât de practice față de seturile clasice?*
  3. *Cum dimensionăm corect lăcașul unui magnet `6 x 2 mm` într-un model construit la scară 5× care va fi printat la 20%?*

### 🔗 Resurse & Linkuri Utile
- **Prezentare Interactivă**: https://tik.tak.md/sites/3DSTAR/?present=lesson-14
- **Model Tinkercad Profesor (`3DS2.14`)**: https://www.tinkercad.com/things/duFcpjethpw-3ds-214
- **Quiz Kahoot (Marea Recapitulare – 28 Întrebări)**: https://create.kahoot.it/details/a79f72e9-0c40-4deb-a5c8-3232a3c00cfc

---

## 2. Pregătirea Lecției (Checklist Profesor)

### Software & Conturi Digitale
- [ ] **Tinkercad Classroom**: Linkul șablonului `3DS2.14` (`https://www.tinkercad.com/things/duFcpjethpw-3ds-214`) pregătit pentru **`Copy and Tinker`** (conține piesele de referință din Lecția 13, siluetele pentru Regină/Cal, coroana radială din cilindri `Hole` + sfera de vârf, baza de `80 mm` etichetată **`loc pentru rege`** și cilindrul `Hole` etichetat **`GAURA MAgnet`** de `31.5 x 11 mm`).
- [ ] **Tab-uri Pregătite**: Prezentarea scurtă cu 2 slide-uri (`presentation_interactive.md`) și **Marea Recapitulare Kahoot** (`quiz.md` / `quiz.xlsx`, 28 întrebări din Lecțiile 00–13).
- [ ] **Bambu Studio**: Profil pregătit pentru scalare uniformă la **20%** (`Wall generator: Arachne`, duză `0.4 mm`), verificând că pereții crucii Regelui și colții coroanei Reginei rămân suficient de groși (min. `1.6 – 2.0 mm` la scara finală).

### Hardware & Imprimante 3D (Bambu Lab A1 / A1 Combo)
- [ ] **Print Demonstrativ**: Bambu Lab A1 calibrată cu PLA pentru a porni un print demonstrativ rapid (o Regină și un Rege la scara **20%** cu lăcașul de magnet dedesubt).
- [ ] **Magneți & Lipici Demo**: Câțiva magneți neodim **`6 x 2 mm`** (și opțional un magnet mai mic de `5 x 2 mm` pentru a arăta că încape ușor lipit în același lăcaș) + o placă/tavă metalică pentru testarea aderenței magnetice.

### Materiale Fizice în Clasă
- [ ] **Piese Fizice de Șah (Cal, Regină, Rege)**: Pentru a arăta diferența clară de siluetă: Calul asimetric, coroana cu colți și bilă a Reginei, înălțimea maximă și crucea Regelui.
- [ ] **Mostră de Piesă Magnetică**: O piesă printată la **20%** cu magnetul **`6 x 2 mm`** montat în bază, pe care elevii o pot înclina pe o suprafață metalică fără să cadă.

---

## 3. Planul de Lecție Minut cu Minut (Timeline Operațional)

| Interval | Etapă | Activitate Principală |
| :--- | :--- | :--- |
| **00:00 – 00:05** | **Pasul 1: Recapitulare & Status Set** | Verificăm rapid cele 3 piese din Lecția 13 (Pion, Turn, Nebun) și anunțăm misiunea de azi: completăm armata de șah și o facem magnetică! |
| **00:05 – 00:15** | **Pasul 2: Lansare Print & Demo Magnet** | Pornim printul demonstrativ la **20%** pe Bambu Lab A1; testăm pe viu piesa cu magnet `6 x 2 mm` pe placa metalică și explicăm regula `31.5 x 11 mm` (5×). |
| **00:15 – 00:28** | **Pasul 3: Mini-Prezentare Interactivă (2 Slide-uri)** | Citire pe roluri din `presentation_interactive.md`: Slide 1 (Silueta Reginei și a Regelui) și Slide 2 (Istoria și utilitatea șahului magnetic). |
| **00:28 – 00:38** | **Pasul 4: Pauză & `Copy and Tinker`** | Pauză de 10 minute, prezență, logare în Tinkercad și deschiderea șablonului `3DS2.14`. |
| **00:38 – 01:00** | **Pasul 5: Demonstrație Live (Cal, Regină & `GAURA MAgnet`)** | Modelăm **Calul** (bază `Revolve` + cap 2D), **Regina** (`Revolve` + coroană din cilindri `Hole` în stea + sferă) și decuparea **`GAURA MAgnet`** sub baze. |
| **01:00 – 01:35** | **Pasul 6: Lucru Practic & Provocarea Regelui** | Elevii finalizează Calul și Regina, construiesc independent **Regele** în zona **`loc pentru rege`** (`80 mm` + cruce) și adaugă **`GAURA MAgnet`** la toate piesele. |
| **01:35 – 01:55** | **Pasul 7: Marea Recapitulare Kahoot (Mega Mix)** | Maratonul special Kahoot cu **28 de întrebări** din `quiz.md` (câte 2 întrebări alese din toate lecțiile `3DS2.0` – `3DS2.13`)! |
| **01:55 – 02:00** | **Pasul 8: Verificare Finală, Salvare & Fotografie** | Denumirea proiectului (`3DS2.14_SahComplet_NumeElev`), verificarea bazelor la `Z = 0` și a lăcașurilor de magneți, plus fotografia de grup cu câștigătorii Mega Quiz-ului. |

---

## 4. Detalierea Fiecărei Etape de Curs

### Pasul 1: Recapitulare & Obiectivul Zilei (00:00 – 00:05)
- Profesorul reamintește rapid progresul din Lecția 13: avem deja **Pionul (`60 mm`)**, **Turnul (`70 mm`)** și **Nebunul (`70 mm`)**.
- Astăzi terminăm „comandanții” armatei (**Calul**, **Regina** și **Regele**) și transformăm întregul set într-un **set de șah magnetic de călătorie**, iar la finalul lecției dăm marea bătălie de cunoștințe: **Mega Kahoot-ul** cu întrebări din toate lecțiile făcute până acum!

---

### Pasul 2: Lansare Print Demonstrativ & Fizica Scării 5× pentru Magneți (00:05 – 00:15)
- Profesorul pornește pe Bambu Lab A1 un print demonstrativ cu piesele scalate exact la **20%**:
  - **Pion**: `60 mm` -> **`12 mm`**
  - **Turn / Nebun / Cal**: `70 mm` -> **`14 mm`**
  - **Regină / Rege**: `80 mm` -> **`16 mm`**
- **Cum calculăm lăcașul de magnet la scară 5×**:
  - Folosim magneți rotunzi din neodim de **`6 x 2 mm`** (diametru `6 mm`, grosime `2 mm`), care încap confortabil chiar și în cea mai mică piesă (Pionul de `12 mm`), lăsând aproape `3 mm` de plastic solid de jur împrejur.
  - Pentru ca magnetul să intre ușor cu o picătură de lipici, adăugăm toleranța FDM (`+0.3 mm` la diametru și `+0.2 mm` la adâncime): lăcaș final = **`6.3 x 2.2 mm`**.
  - Înmulțim cu `5` pentru scara noastră mare din Tinkercad -> cilindrul **`GAURA MAgnet`** are exact **`31.5 mm` diametru** și **`11 mm` înălțime**!
  - Bonus practic: dacă elevii cumpără acasă magneți puțin mai mici (de exemplu `5 x 2 mm` sau `4 x 2 mm`), îi pot lipi pur și simplu în interiorul aceluiași lăcaș fără să modifice modelul 3D.

---

### Pasul 3: Mini-Prezentare Interactivă – 2 Slide-uri (00:15 – 00:28)
Se parcurg cele 2 slide-uri concise din `presentation_interactive.md` (citire pe roluri de către elevi, urmată de discuție rapidă de 2–3 minute pe fiecare slide):

1. **Slide 1 – Regina și Regele: Ce le Face Unice în Siluetă?**:
   - **Regina** este a doua cea mai înaltă piesă și se recunoaște instant după **coroana cu colți ascuțiți** (crenelată radial) și **mica sferă (*orb*)** din centrul coroanei.
   - **Regele** este **cea mai înaltă și mai impunătoare piesă** de pe tablă, având o bază lată și o **cruce regală** chiar în vârf.
   - În designul de șah (standardul *Staunton*), silueta de sus este cea mai importantă: chiar și din lateral sau într-o umbră, jucătorul trebuie să distingă imediat Regina de Rege fără să se încurce.
2. **Slide 2 – Cum a Apărut Șahul Magnetic și De Ce Este Atât de Practic?**:
   - Primele seturi de șah de călătorie din secolul al XIX-lea foloseau **cuie din lemn/os** care se înfigeau în găuri pe tablă (*peg-in-hole*), dar erau lente și fragile.
   - Odată cu apariția magneților compacți din ferită (mijlocul secolului XX) și mai târziu a magneților super-puternici din **neodim**, tabla metalică cu piese magnetice a revoluționat șahul portabil.
   - Piesele rămân lipite de tablă în tren, mașină, avion sau în parc pe vânt, iar partida poate fi chiar închisă și continuată mai târziu fără ca piesele să alunece!

---

### Pasul 4: Pauză Scurtă & `Copy and Tinker` (00:28 – 00:38)
Pauză de 10 minute. La revenire, elevii se conectează în Tinkercad Classroom, deschid șablonul **`3DS2.14`** (`https://www.tinkercad.com/things/duFcpjethpw-3ds-214`) și apasă **`Copy and Tinker`**.

---

### Pasul 5: Demonstrația Profesorului în Tinkercad (00:38 – 01:00)

#### 1. Calul (*Knight* — Baza `70 mm`, Asimetric)
- Explicăm de ce Calul este diferit de toate celelalte piese: **nu are simetrie de rotație** (dacă am roti un profil de cal la 360° cu `Revolve`, am obține o ciupercă ciudată, nu un cal!).
- **Soluția hibridă**:
  1. Modelăm doar **piedestalul/baza circulară** (`70 mm`) cu `Revolve` (exact ca la Turn/Nebun).
  2. Capul Calului se construiește separat prin extrudarea profilului 2D (cu `Sketch` / siluetă extrudată, grosime ~`24–28 mm` la scara 5×, ușor teșit sau rotunjit pe margini), se ridică pe verticală, se centrează (`Align` -> `L`) pe baza de `70 mm` și se grupează (`Ctrl + G`).

#### 2. Regina (*Queen* — Baza `80 mm`, Coroană Radială + Sferă)
1. **Corpul prin `Revolve`**: Pe baza de **`80 mm`** și folosind imaginea de referință din șablon, desenăm jumătatea profilului Reginei (bază lată, talie grațioasă, guler și o coroană evazată/rotunjită sus) și rotim 360°.
2. **Sculptarea Coroanei Reginei cu Cilindri `Hole` în Stea**:
   - Arătăm trucul din șablon (grupul de cilindri orizontali `Hole` dispuși în stea deasupra Reginei): un cilindru orizontal `Hole` duplicat (`Ctrl + D`) și rotit succesiv la **`60°`** (3 cilindri = 6 crestături) sau **`45°`** (4 cilindri = 8 crestături), poziționat pe marginea superioară a coroanei.
   - Când grupăm (`Ctrl + G`) corpul Reginei cu această „stea” de cilindri `Hole`, marginea coroanei capătă instantaneu **colții eleganți și simetrici** ai unei coroane regale!
3. **Sfera din Vârf (*Orb*)**: Așezăm o mică `Sphere` (diametru ~`16–20 mm` la scara 5×) exact în centrul coroanei (`Align` -> `L`), ușor îngropată ca să fie bine sudată la printare, și grupăm totul (`Ctrl + G`).

#### 3. Aplicarea **`GAURA MAgnet`** (`31.5 x 11 mm`) sub Fiecare Piesă
1. Duplicăm (`Ctrl + D`) cilindrul **`GAURA MAgnet`** din șablon (păstrând întotdeauna originalul de rezervă!).
2. Verificăm că cilindrul `Hole` stă exact pe `Workplane` (`Z = 0`, tasta `D`) și are dimensiunile **`31.5 x 31.5 mm`** și înălțime **`11 mm`**.
3. Selectăm piesa de șah + copia de `GAURA MAgnet`, apăsăm **`Align` (`L`)** și centrăm pe **X** și **Y** (fără a o ridica pe Z!).
4. Grupăm (`Ctrl + G`) -> întoarcem camera pe sub `Workplane` ca să verificăm că gaura circulară perfectă a apărut exact în centrul bazei!

---

### Pasul 6: Lucru Practic Elevi & Provocarea Independentă — Regele (`loc pentru rege`, `80 mm`) (01:00 – 01:35)
1. Elevii finalizează mai întâi **Calul (`70 mm`)** și **Regina (`80 mm`)** (inclusiv coroana cu cilindri radiali `Hole` și sfera de vârf).
2. **Misiunea Independentă — Regele (*King*) în zona `loc pentru rege` (`80 mm`)**:
   - Elevii caută o imagine clară din profil a unui **Rege de șah** (*„chess king silhouette”* / *„staunton king side view”*).
   - Folosind baza cilindrică portocalie de **`80 mm`** deja pregătită lângă textul **`loc pentru rege`**, modelează corpul Regelui cu **`Revolve`** — atenție: Regele trebuie să fie **mai înalt decât Regina**!
   - **Crucea Regală din Vârf**: Construiesc crucea din **2 forme `Box`** (una verticală și una orizontală, cu grosime minimă **`10 mm`** la scara 5×, astfel încât la 20% să aibă **`2 mm`** și să nu se rupă la printare!), o centrează pe capul Regelui (`Align` -> `L`) și grupează (`Ctrl + G`).
3. **Finalizare Magnetică**: Elevii aplică **`GAURA MAgnet`** (`31.5 x 11 mm`) la baza tuturor celor 6 tipuri de piese (Pion, Turn, Nebun, Cal, Regină, Rege) și șterg etichetele de ghidaj (`loc pentru rege`, `GAURA MAgnet`, pozele de referință) înainte de salvare.
- **Checklist Verificare Profesor**:
  - [ ] Diametre corecte: **Pion `60 mm`**, **Turn / Nebun / Cal `70 mm`**, **Regină / Rege `80 mm`**.
  - [ ] **Regele** este cea mai înaltă piesă și are crucea suficient de groasă (min. `10 mm` în Tinkercad).
  - [ ] Fiecare piesă are **`GAURA MAgnet`** (`31.5 x 11 mm`) centrată dedesubt la `Z = 0` (vizibilă de sub `Workplane`).
  - [ ] Toate piesele stau plat pe `Workplane` (`Z = 0`), gata pentru export STL și scalare la **20%** în Bambu Studio.

---

### Pasul 7: Marea Recapitulare Kahoot – Mega Mix (28 Întrebări) (01:35 – 01:55)
Profesorul lansează **Marea Recapitulare Kahoot** din `quiz.md` (importată direct din `quiz.xlsx`): un quiz special de **28 de întrebări** format din **câte 2 întrebări selecționate din fiecare lecție parcursă până acum (`3DS2.0` – `3DS2.13`)** — de la istoria imprimării 3D și CAD, la Pixel Art, Medalii, Bani, Puzzle, NFC, Fidget Toys, Roți Dințate, Arcuri, Zaruri și Șah!
- Ritmul este alert (`20 secunde` / întrebare), cu pauze scurte de 5–10 secunde la întrebările unde clasa a greșit mai mult, pentru a consolida cele mai importante concepte din primele 2 module.

---

### Pasul 8: Salvare Finală & Fotografie de Grup (01:55 – 02:00)
- Elevii redenumesc proiectul final: `3DS2.14_SahComplet_NumeElev` (gata de exportat și printat în loturi la scara **20%** în Bambu Studio).
- **Încheiere**: Felicităm podiumul **Mega Kahoot-ului** și facem fotografia de grup pentru finalizarea setului complet de șah magnetic!
