# Lecția 13 [3DS2.13]: Fabrica de Jucării – Istoria Șahului, Unealta `Revolve` & Primele 3 Piese de Șah (Pion, Turn, Nebun)

## 1. Informații Generale despre Lecție & Întrebări Esențiale

- **Cod Lecție**: `3DS2.13`
- **Grupa de Vârstă**: 10–12 ani (Nivel Start)
- **Durata Totală**: 120 minute (2 ore didactice)
- **Modulul**: Modulul 2 – Fabrica de Jucării
- **Proiectul Practic**: **Setul de Șah 3D – Partea 1 (Pion, Turn & Nebun cu Unealta `Revolve`)** – începem construcția propriului set complet de șah modelând piesele la **scară mărită (5×)** pentru precizie maximă în Tinkercad (platformă cilindrică de bază de **`60 mm`** pentru Pion, **`70 mm`** pentru Turn/Nebun/Cal și **`80 mm`** pentru Rege/Regină), urmând ca în lecția următoare să finalizăm restul pieselor, să decupăm lăcașurile pentru magneți **`6 x 2 mm`** (cilindru `Hole` de **`31.5 x 11 mm`** în Tinkercad -> `6.3 x 2.2 mm` la printare; dacă se folosesc magneți mai mici, aceștia se pot lipi ușor în interior) și să scalăm tot setul la **20%** (`12 mm`, `14 mm`, `16 mm`). Astăzi învățăm **unealta `Revolve`** (revoluție 360° în jurul axei verticale): elevii dau **`Copy and Tinker`** pe șablonul profesorului (care are deja cilindrii de bază și pozele de referință verticale pentru **Pion** și **Turn**), modelează Pionul și Turnul (cu creneluri decupate în cruce), apoi caută singuri o imagine de referință pentru **Nebun (*Bishop*)** și îl construiesc independent!
- **Întrebări Esențiale**:
  1. *Când și unde a apărut șahul și cum a evoluat din jocul antic indian Chaturanga până astăzi?*
  2. *De ce este șahul unul dintre cele mai celebre jocuri din lume (strategie pură fără noroc)?*
  3. *Ce reprezintă fiecare piesă de șah din punct de vedere istoric (armata antică și medievală)?*
  4. *Din ce materiale erau fabricate piesele de șah de-a lungul timpului și cum ne ajută unealta 3D `Revolve` să modelăm piese perfect simetrice?*

### 🔗 Resurse & Linkuri Utile
- **Prezentare Interactivă**: https://docs.google.com/presentation/d/1zUHRV5qDSQXIvvUjhz6gr22TvC9wDyJqWh8SGyxWbDs/edit?usp=sharing
- **Quiz Kahoot**: https://create.kahoot.it/details/27896699-e251-4bb0-8e2f-cf918b687a75
- **Șablon Tinkercad (`Copy and Tinker` – Pion & Turn)**: https://tik.tak.md (Cod: **`CHESSP1`**)
- Model tinkerCAD pentru profesor: https://www.tinkercad.com/things/9E3j0KXvN9q-3ds-213
---

## 2. Pregătirea Lecției (Checklist Profesor)

### Software & Conturi Digitale
- [ ] **Tinkercad Classroom**: Codul clasei proiectat pe tablă și linkul public al șablonului profesorului (**`Copy and Tinker`**) pregătit și partajat în clasă.
- [ ] **Șablonul Tinkercad Verificat**: Conține baza cilindrică de **`60 mm`** + imaginea verticală a **Pionului** și baza cilindrică de **`70 mm`** + imaginea verticală a **Turnului** (aliniate exact pe axa centrală).
- [ ] **Unealta `Sketch` -> `Revolve` Verificată**: Verificați funcționarea desenării profilului pe jumătate (*half-profile*) și revoluția la 360° în Tinkercad.
- [ ] **Tab-uri Pregătite**: Prezentarea interactivă (`presentation_interactive.md` / `index.html`) și quiz-ul Kahoot (`quiz.md` / `quiz.xlsx`).
- [ ] **Bambu Studio**: Profil configurat pentru scalare uniformă la **20%–25%** (de verificat grosimea minimă a crenelurilor Turnului la scara finală cu duza de `0.4 mm` și `Wall generator: Arachne`).

### Hardware & Imprimante 3D (Bambu Lab A1 / A1 Combo)
- [ ] **Colectarea Modelelor din Lecția 12**: Toate **zarurile echilibrate (`60 mm²` per față)** și **seturile de 4 pioni colorați** din Lecția 12 sunt printate și pregătite pentru fiecare elev.
- [ ] **Imprimantă Pregătită**: Bambu Lab A1 calibrată, platou curat și două culori contrastante de PLA (ex. Alb și Negru sau Verde pastel și Gri) pentru printarea demonstrativă a primelor piese de șah la scară 25%.

### Materiale Fizice în Clasă
- [ ] **Un Set Fizic de Șah (măcar 1 Pion, 1 Turn, 1 Nebun, 1 Cal, 1 Regină, 1 Rege)**: Pentru a arăta pe viu simetria de rotație (strunjire) a Pionului, Turnului și Nebunului față de Cal.
- [ ] **Mostră Printată 3D**: Un Pion și un Turn printate la scară `20%` vs `25%`, astfel încât clasa să vadă diferența reală de mărime față de modelul uriaș (`60–70 mm`) din Tinkercad.

---

## 3. Planul de Lecție Minut cu Minut (Timeline Operațional)

| Interval | Etapă | Activitate Principală |
| :--- | :--- | :--- |
| **00:00 – 00:10** | **Pasul 1: Colectare Lecția 12** | Înmânarea zarurilor echilibrate și a celor 4 pioni colorați din Lecția 12; 3 minute de aruncări de test, apoi „Parcarea Jucăriilor”. |
| **00:10 – 00:20** | **Pasul 2: Lansare Print & Intro Șah** | Pornirea printului demonstrativ (Pion + Turn la 25%) pe Bambu Lab A1; observarea simetriei pieselor fizice de șah. |
| **00:20 – 00:40** | **Pasul 3: Prezentare Interactivă** | Citire pe roluri din `presentation_interactive.md` (4 slide-uri): apariția șahului, faima lui, semnificația pieselor și materialele din istorie. |
| **00:40 – 00:50** | **Pasul 4: Pauză & `Copy and Tinker`** | Pauză de 10 minute, prezență, logare în Tinkercad și apăsarea butonului **`Copy and Tinker`** pe șablonul profesorului. |
| **00:50 – 01:15** | **Pasul 5: Demonstrație Live (`Revolve`)** | Modelarea **Pionului** (`60 mm`) și a **Turnului** (`70 mm` + decuparea celor 4 creneluri cu 1 cilindru și 2 cuburi `Hole` în cruce) folosind `Revolve`. |
| **01:15 – 01:45** | **Pasul 6: Lucru Practic & Provocarea Nebunului** | Elevii construiesc Pionul și Turnul pe șablon, apoi caută singuri o poză de **Nebun (*Bishop*)**, adaugă o bază de `70 mm` și îl modelează cu `Revolve` + tăietura oblică! |
| **01:45 – 01:55** | **Pasul 7: Quiz Kahoot** | Jocul celor 12 întrebări teoretice din `quiz.md` (istoria șahului, Chaturanga, semnificația pieselor și materiale). |
| **01:55 – 02:00** | **Pasul 8: Salvare & Fotografie** | Denumirea proiectului (`3DS2.13_SahPartea1_NumeElev`), verificare bază la `Z = 0` și fotografia de grup cu zarurile & pionii din Lecția 12. |

---

## 4. Detalierea Fiecărei Etape de Curs

### Pasul 1: Colectarea Modelelor din Lecția 12 (00:00 – 00:10)
- Elevii își primesc **zarul echilibrat** (`60 mm²` per față) și **cei 4 pioni colorați** printați din Lecția 12.
- Testează câteva aruncări rapide pe bancă, verificând suma fețelor opuse = 7 și proporțiile găurilor egale, apoi așază setul în colțul mesei („Parcarea Jucăriilor”).
- Profesorul face tranziția: săptămâna trecută am făcut piese simple de *Ludo*; astăzi trecem la regele tuturor jocurilor de masă și începem să proiectăm **propriul nostru set complet de șah**!

---

### Pasul 2: Pregătirea Printării & Secretul Simetriei de Rotație (00:10 – 00:20)
- Profesorul pornește printul demonstrativ al unui Pion și al unui Turn (scalate la `25%` în Bambu Studio) pe Bambu Lab A1.
- Profesorul ridică un Pion fizic de șah și îl rotește între degete: *„Priviți forma lui din față, din lateral și din spate — arată absolut identic din orice unghi! În atelierele de tâmplărie, piesele de șah se fac la strung, rotind o bucată de lemn. În modelarea 3D avem un „strung digital” care se numește **`Revolve`**!”*
- Explicăm și **regula scării mărite (5×)**: lucrăm foarte mare în Tinkercad (**`60 mm`** baza Pionului, **`70 mm`** Turnul/Nebunul/Calul, **`80 mm`** Regele/Regina) ca să putem trasa curbele extrem de precis fără să ne chinuim cu milimetri minusculi; la final, în Bambu Studio, micșorăm tot setul la **20%** (`12 mm`, `14 mm`, `16 mm`), pregătit pentru magneți neodim **`6 x 2 mm`** (lăcaș **`31.5 x 11 mm`** în Tinkercad -> `6.3 x 2.2 mm` printat; magneții mai mici se pot lipi direct în interior).

---

### Pasul 3: Descoperirea Noii Teme & Prezentarea Interactivă (00:20 – 00:40)
Se parcurg cele 4 slide-uri din `presentation_interactive.md` (sau `index.html`). Elevii citesc pe rând propozițiile numerotate cu voce tare:

1. **Când a Apărut Șahul?**: În India antică, în secolul al VI-lea d.Hr. (~1.500 de ani în urmă), din jocul regal **Chaturanga** („patru divizii ale armatei”). A ajuns în Persia sub numele *Shatranj* (de unde vine **„Șah Mat”** — *Shah Mat*, „Regele este prins fără scăpare”), apoi în Europa medievală.
2. **De Ce Este Șahul Atât de Celebru?**: Zero noroc și zero zaruri — 100% strategie pură și informație completă. Există mai multe partide posibile de șah decât atomii din universul observabil, antrenează memoria și concentrarea și este un sport mondial cu campioni și supercomputere AI (Deep Blue, Stockfish).
3. **Ce Reprezintă Piesele de Șah?**: O armată antică pe 64 de pătrate — **Pionul** (infanteria din linia întâi), **Turnul** (carul de luptă / fortăreața), **Calul** (cavaleria care sare obstacole), **Nebunul** (elefantul de război indian / consilierul regal), **Regina** (cel mai puternic comandant) și **Regele** (conducătorul care trebuie protejat).
4. **Din Ce Materiale erau Făcute Piesele?**: Lemn cioplit și os/fildeș în antichitate și Evul Mediu (celebrele piese *Lewis Chessmen* din secolul XII sculptate din colț de morsă), marmură, metal, sticlă, plastic turnat (designul standard **Staunton** din 1849), iar astăzi **plastic PLA imprimat 3D**.

---

### Pasul 4: Pauză Scurtă & `Copy and Tinker` (00:40 – 00:50)
Pauză de 10 minute. La revenire, elevii se conectează în Tinkercad Classroom, deschid linkul șablonului profesorului și apasă **`Copy and Tinker`** (obținând instantaneu baza cilindrică de `60 mm` + imaginea Pionului și baza cilindrică de `70 mm` + imaginea Turnului).

---

### Pasul 5: Demonstrația Profesorului în Tinkercad — Unealta `Revolve` (00:50 – 01:15)

#### Piesa 1: Pionul (*Pawn* — Baza `60 mm`)
1. **Poziționarea Camerei**: Apăsați **`Front View`** și comutați pe **`Orthographic / Flat View`** (pentru a vedea imaginea verticală a Pionului perfect drept, fără distorsiune de perspectivă!).
2. **Desenarea Jumătății de Profil (`Half-Profile`)**:
   - Activați unealta **`Revolve`** (sau `Sketch` -> profil închis pentru `Revolve`).
   - **Regula de aur a lui `Revolve`**: desenăm **DOAR jumătatea dreaptă** (sau stângă) a siluetei Pionului, pornind exact din centrul bazei cilindrice de `60 mm`, urmărind marginea exterioară (treptele bazei, talia subțire, gulerul și jumătatea sferei din vârf) și **închizând profilul cu o linie verticală dreaptă exact pe axa centrală**!
3. **Revoluția la 360°**:
   - Finalizați schița și aplicați rotația la **360°** în jurul axei verticale centrale. Pionul 3D perfect simetric apare instantaneu!
   - Aliniați-l concentric (`Align` -> `L`) cu baza cilindrică de `60 mm` (sau verificați că baza lui atinge exact `Z = 0` și diametrul bazei este `60 mm`).

#### Piesa 2: Turnul (*Rook* — Baza `70 mm` + Creneluri în Cruce)
1. **Corpul Turnului prin `Revolve`**:
   - Repetați tehnica `Revolve` pe baza de **`70 mm`** folosind imaginea verticală a Turnului din șablon: trasați doar **jumătatea profilului** (baza lată de `70 mm`, treptele, corpul ușor curbat spre interior și coroana cilindrică solidă sus — **fără** a încerca să desenați crenelurile din profil!).
   - Rotiți 360° pentru a obține un Turn neted cu partea de sus complet plată și solidă.
2. **Decuparea Crenelurilor (*Battlements*) cu `Hole`**:
   - **Adâncitura centrală**: Așezați un `Cylinder` de tip **Hole** mai mic decât coroana (lăsând pereții coroanei groși și solizi — minimum `10–12 mm` grosime la scara mare, ca să rămână cel puțin `2–2.5 mm` după scalarea la `20%–25%`!), coborât `~12–15 mm` în partea de sus a Turnului.
   - **Cele 4 creneluri în cruce**: Creați un `Box` lung de tip **Hole** (lățime `~14–16 mm`, înălțime `~14 mm`, lungime mai mare decât diametrul coroanei), centrați-l pe partea de sus a Turnului (`Align` -> `L`), apoi duplicați-l (`Ctrl + D`) și rotiți copia la **`90°`** pentru a forma o cruce (`+`) deasupra coroanei.
   - Selectați Turnul + cilindrul `Hole` + cele 2 cutii `Hole` în cruce și grupați (`Ctrl + G`) -> apar instantaneu cele **4 creneluri perfecte** de castel!

---

### Pasul 6: Lucru Practic Elevi & Provocarea Independentă — Nebunul (*Bishop*, Baza `70 mm`) (01:15 – 01:45)
1. Elevii finalizează mai întâi **Pionul (`60 mm`)** și **Turnul (`70 mm`)** pornind de la șablonul `Copy and Tinker`.
2. **Misiunea Independentă — Piesa 3: Nebunul (*Bishop*)**:
   - Elevii caută singuri pe Google o imagine clară din profil a unui **Nebun de șah** (cuvinte cheie: *„chess bishop silhouette”* sau *„staunton bishop side view”*).
   - Creează un cilindru de bază de **`70 mm`** diametru, așază imaginea verticală pe centru și modelează corpul Nebunului cu **`Revolve`** (bază `70 mm`, corp elegant, cap în formă de mitră ascuțită cu o mică biluță în vârf).
   - **Detaliul final al Nebunului**: Adaugă un `Box` subțire de tip **Hole** (grosime `~6–8 mm` la scara mare), înclinat la **45°**, poziționat în lateralul capului Nebunului (intrând doar pe jumătate, ca să nu taie complet vârful!) și grupează (`Ctrl + G`) pentru a obține celebra crestătură oblică a Nebunului!
- **Checklist Verificare Profesor (înainte de salvare)**:
  - [ ] Diametrele bazelor sunt corecte: **Pion = `60 mm`**, **Turn = `70 mm`**, **Nebun = `70 mm`**.
  - [ ] Nicio piesă nu are gaură centrală accidentală (profilul `Revolve` a fost închis exact pe axa centrală!).
  - [ ] Pereții crenelurilor Turnului și vârful Nebunului sunt suficient de groși ca să reziste la scalarea de **20%–25%** (`min. 8–10 mm` la scara mare = `2 mm` la printare).
  - [ ] Toate cele 3 piese stau plat pe `Workplane` (`Z = 0`, tasta `D`) și pozele de referință au fost șterse sau mutate deoparte înainte de salvare.

---

### Pasul 7: Joc Quiz Kahoot / Evaluare Interactivă (01:45 – 01:55)
Profesorul rulează cele **12 întrebări teoretice** din `quiz.md` (importate din `quiz.xlsx`) despre originea șahului, *Chaturanga*, *Șah Mat*, cele mai mari avantaje strategice, semnificația pieselor și materialele istorice (*Lewis Chessmen*, *Staunton*).

---

### Pasul 8: Salvare & Fotografie de Grup (01:55 – 02:00)
- Elevii redenumesc proiectul: `3DS2.13_SahPartea1_NumeElev` (păstrăm proiectul curat în Tinkercad **fără a-l printa astăzi** — în Lecția 14 continuăm cu restul pieselor, adăugăm lăcașurile pentru magneți **`6 x 2 mm`** — cilindru `Hole` de **`31.5 x 11 mm`** în Tinkercad, scalat la **20%** -> `6.3 x 2.2 mm` — și pregătim printarea!).
- **Încheiere**: Fotografie de grup cu **zarurile echilibrate și cei 4 pioni colorați** din Lecția 12!
