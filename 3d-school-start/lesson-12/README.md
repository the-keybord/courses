# Lecția 12 [3DS2.12]: Fabrica de Jucării – Istoria Jocurilor de Masă, Zarul Echilibrat & Setul de 4 Pioni

## 1. Informații Generale despre Lecție & Întrebări Esențiale

- **Cod Lecție**: `3DS2.12`
- **Grupa de Vârstă**: 10–12 ani (Nivel Start)
- **Durata Totală**: 120 minute (2 ore didactice)
- **Modulul**: Modulul 2 – Fabrica de Jucării
- **Proiectul Practic**: **Set de Joc de Masă 3D (Zar Echilibrat + 4 Pioni Clasici)** – proiectăm un **zar cubic de 20 x 20 x 20 mm** cu margini rotunjite (`Bevel`) în care **fiecare dintre cele 6 fețe are exact aceeași arie și același volum de plastic decupat** (`60 mm²` pe fiecare față, indiferent că are 1 sau 6 simboluri), pentru a păstra centrul de masă (*center of mass*) perfect echilibrat, plus un **set de 4 pioni clasici** (roșu, galben, verde, albastru) construiți cu ajutorul uneltei magnetice **`Cruise`** (`C`) din Tinkercad.
- **Întrebări Esențiale**:
  1. *Când au apărut primele jocuri de masă (board games) din istorie și care sunt cele mai populare jocuri de masă din lume astăzi?*
  2. *Când a fost inventat zarul și ce regulă matematică respectă fețele opuse ale unui zar modern?*
  3. *Cum a apărut combinația clasică de 4 pioni colorați diferit și un zar (din jocuri precum Ludo / „Nu te supăra, frate!”)?*
  4. *De ce trebuie un zar să aibă greutate egală pe fiecare față și cum putem modela 3D un zar în care fiecare față pierde exact aceeași cantitate de material?*

### 🔗 Resurse & Linkuri Utile
- **Prezentare Interactivă**: (https://docs.google.com/presentation/d/1y0iFm4HFipdItYsnq8mOjKb3lqZZOJ0YBEqujbvygs8/edit?usp=sharing)
- **Quiz Kahoot**: (https://create.kahoot.it/details/390e47ca-1485-4166-9e61-4bb375c0a731)

TinkerCad: https://www.tinkercad.com/things/05cFCLzMW60-3ds-212
---

## 2. Pregătirea Lecției (Checklist Profesor)

### Software & Conturi Digitale
- [ ] **Tinkercad Classroom**: Codul clasei proiectat pe tablă și lista cu nickname-urile elevilor pregătită pentru conectare rapidă.
- [ ] **Verificare Unealtă Magnet (`Cruise`, tasta `C`)**: Verificați în Tinkercad funcționarea uneltei **`Cruise`** (pictograma de magnet din bara superioară sau tasta `C`) pentru a lipi automat grupurile de găuri pe fiecare față a cubului și pentru a stivui formele pionului.
- [ ] **Tab-uri Pregătite**: Prezentarea interactivă (`presentation_interactive.md`) deschisă pe proiector și quiz-ul Kahoot (`quiz.md`) pregătit în fundal.
- [ ] **Bambu Studio**: Profil pregătit pentru duza de `0.4 mm`, strat `0.16 mm` sau `0.20 mm`, cu umplere simetrică (**`Sparse infill pattern: Gyroid`** sau **`Cubic`**, ideal `100%` sau `30%` simetric pentru zaruri) astfel încât echilibrul mecanic al zarului să rămână real și după printare.

### Hardware & Imprimante 3D (Bambu Lab A1 / A1 Combo)
- [ ] **Colectarea Modelelor din Lecția 11**: Toate Fidget Joystick-urile din Lecția 11 (cele 2 piese separate: ansamblul cu arc spiralat + cupa de bază) sunt printate, curățate și pregătite pentru fiecare elev.
- [ ] **Imprimantă Pregătită**: Bambu Lab A1 (sau A1 Combo cu AMS lite) calibrată, platou curat și filament alb (pentru zaruri) plus culori clasice de joc (roșu, galben, verde, albastru) pentru seturile de pioni.

### Materiale Fizice în Clasă
- [ ] **Un Zar Clasic Fizic**: Pentru a demonstra pe viu regula fețelor opuse care dau suma 7 și pentru a observa diferența de material scobit dintre fața `1` și fața `6`.
- [ ] **4 Pioni Clasici Colorati (Roșu, Galben, Verde, Albastru)** (sau o tablă de *Ludo* / *Nu te supăra, frate!*): Pentru a face legătura concretă la începutul prezentării.
- [ ] **Mostră Demonstrativă 3D**: Un zar echilibrat și un pion printat 3D din PLA, pentru ca elevii să vadă proporțiile reale ale fețelor cu arie egală (`60 mm²`).

---

## 3. Planul de Lecție Minut cu Minut (Timeline Operațional)

| Interval | Etapă | Activitate Principală |
| :--- | :--- | :--- |
| **00:00 – 00:10** | **Pasul 1: Colectare & Testare** | Înmânarea Fidget Joystick-urilor din Lecția 11 (2 piese); asamblarea arcului pe cupa de bază și testarea cursei la 360°. |
| **00:10 – 00:20** | **Pasul 2: Lansare Print & Provocare** | Pornirea printului demonstrativ (zar echilibrat + pioni) pe Bambu Lab A1; mini-dezbatere: „Poate un zar cu găuri egale să trișeze?”. |
| **00:20 – 00:40** | **Pasul 3: Prezentare Interactivă** | Citire pe roluri din `presentation_interactive.md`: istoria board games, top jocuri, invenția zarului, Pachisi/Ludo și fizica echilibrului. |
| **00:40 – 00:50** | **Pasul 4: Pauză & Conectare** | Pauză activă de 10 minute, prezență și logare în Tinkercad Classroom. |
| **00:50 – 01:15** | **Pasul 5: Demonstrație Live Profesor** | Modelarea în Tinkercad a zarului echilibrat (`60 mm²` per față) folosind unealta Magnet (`Cruise` / `C`) și construcția celor 4 pioni clasici. |
| **01:15 – 01:45** | **Pasul 6: Lucru Practic Elevi** | Elevii construiesc propriul zar echilibrat și cei 4 pioni; profesorul verifică aria fețelor, regula sumei 7 și alinierea pieselor. |
| **01:45 – 01:55** | **Pasul 7: Quiz Kahoot** | Jocul celor 12 întrebări teoretice din `quiz.md` (istoria jocurilor de masă, zaruri, pioni și echilibru). |
| **01:55 – 02:00** | **Pasul 8: Salvare & Fotografie** | Denumirea proiectului, export STL, verificare în Bambu Studio și fotografia de grup cu Fidget Joystick-urile din Lecția 11. |

---

## 4. Detalierea Fiecărei Etape de Curs

### Pasul 1: Colectarea Modelelor din Lecția 11 & Testarea Fidget Joystick-ului (00:00 – 00:10)
- Elevii primesc cele 2 piese printate ale propriului **Fidget Joystick** din Lecția 11 (ansamblul superior cu arc spiralat plan și cupa de bază).
- Fiecare elev așază marginea inelului exterior pe pragul interior al cupei de bază și testează înclinarea la 360° și revenirea elastică a plasticului PLA.
- După 3 minute de testare, aplicăm regula „Parcarea Jucăriilor”: joystick-urile se așază în colțul mesei pentru a păstra atenția pe noua misiune din *Fabrica de Jucării*.
- Profesorul introduce tema zilei: astăzi construim piesele esențiale ale oricărui joc de masă — un **zar corect din punct de vedere matematic și fizic** și un **set complet de 4 pioni**.

---

### Pasul 2: Pregătirea Printării & Provocarea Zarului „Corect” (00:10 – 00:20)
- Profesorul pornește printul demonstrativ al unui zar echilibrat și al unui set de pioni pe Bambu Lab A1 (sau A1 Combo cu 4 culori).
- **Întrebarea de deschidere**: Profesorul ridică un zar clasic și întreabă clasa:
  - *„Uitați-vă la fața cu 1 punct și la fața cu 6 puncte. Dacă scobim 6 găuri egale pe o parte și doar 1 gaură pe partea opusă, care parte a cubului rămâne mai grea?”*
  - Elevii deduc rapid că partea cu `1` are mai mult plastic rămas (este mai grea), iar partea cu `6` este mai ușoară! Din cauza gravitației, partea grea (`1`) tinde să cadă mai des în jos, lăsând fața `6` în sus!
  - Profesorul anunță misiunea inginerească a lecției: *„Astăzi nu facem un zar obișnuit. Proiectăm un zar inteligent în care fiecare față pierde EXACT aceeași cantitate de plastic!”*

---

### Pasul 3: Descoperirea Noii Teme & Prezentarea Interactivă (00:20 – 00:40)
Se parcurg cele 5 slide-uri din `presentation_interactive.md`. Elevii citesc pe rând propozițiile numerotate cu voce tare, iar profesorul conectează informațiile cu exemple din jocurile pe care le joacă ei acasă.

Concepte esențiale fixate în această etapă:
1. **Apariția Jocurilor de Masă (*Board Games*)**: Jocurile de masă au peste 5.000 de ani. Printre cele mai vechi din lume sunt **Senet** (Egiptul Antic, acum ~5.000 de ani) și **Jocul Regal din Ur** (Mesopotamia, acum ~4.500 de ani).
2. **Cele Mai Populare Jocuri de Masă**: De la clasicele milenare de strategie (Șah, Table / Backgammon, Go, Dame) până la hiturile moderne de familie jucate în toată lumea (Monopoly, Catan, Scrabble, Uno, Ludo).
3. **Invenția Zarului**: Înainte de cuburi, oamenii aruncau oase mici de animale (*knucklebones*) sau bețișoare plate. Primele zaruri cubice cu 6 fețe din lut ars au fost descoperite în Valea Indusului și în Iran (*Shahr-i Sokhta*), acum aproximativ **4.500 de ani**. Pe un zar modern standard, suma oricăror două fețe opuse este mereu **7** (`1 + 6`, `2 + 5`, `3 + 4`).
4. **Originea Setului Clasic (4 Pioni Colorați + 1 Zar)**: Totul pornește din India antică, de la jocul **Pachisi** (o tablă în formă de cruce pentru 4 jucători). La finalul secolului al XIX-lea, britanicii au simplificat regulile, au înlocuit scoicile cu un singur zar cubic și au lansat jocul **Ludo** (cunoscut și ca *„Nu te supăra, frate!”*), consacând setul clasic de **4 culori distincte** (roșu, galben, verde, albastru) și **1 zar**.
5. **Fizica Echilibrului unui Zar**: Un zar corect oferă fiecărei fețe o șansă exactă de `1 din 6` doar dacă **centrul de masă (*center of mass*)** se află exact în mijlocul cubului. Dacă scobim găuri adânci de aceeași mărime, fața `6` devine mai ușoară decât fața `1`. Soluția inginerească: fie umplem găurile cu vopsea de aceeași densitate (ca la zarurile de precizie), fie **dimensionăm găurile astfel încât suma ariilor decupate pe fiecare față să fie identică**.

---

### Pasul 4: Pauză Scurtă & Prezență (00:40 – 00:50)
Pauză de 10 minute pentru mișcare, hidratare, prezență și conectare în Tinkercad Classroom.

---

### Pasul 5: Demonstrația Profesorului în Tinkercad (00:50 – 01:15)
Profesorul demonstrează pas cu pas construcția **zarului echilibrat** și a **setului de 4 pioni**, punând accent pe **unealta Magnet (`Cruise`, tasta `C`)** și pe calculul simplu al ariilor egale (`60 mm²`).

#### Partea A: Zarul Echilibrat (Aria Găurilor = `60 mm²` pe Fiecare Față)

1. **Corpul Cubului cu Margini Rotunjite (`Bevel`)**:
   - Trageți pe plan un `Box` roșu cu dimensiunile **`20 x 20 x 20 mm`**.
   - În fereastra de proprietăți (*Shape Inspector*), setați **`Radius`** (rotunjirea marginilor / `Bevel`) la **`2`** și **`Steps`** la **`10`** (sau maxim), astfel încât colțurile să fie netede și zarul să se rostogolească lin pe masă.

2. **Construirea Celor 6 Fețe cu Volum Egal de Gaură (`60 mm²` fiecare)**:
   - Explicați elevilor secretul matematic: cel mai mic număr care se împarte exact la 1, 2, 3, 4, 5 și 6 este **60**! Toate blocurile vor avea aceeași grosime (**înălțime `2 mm`**) și vor fi împinse la aceeași adâncime în zar (`1 mm`), deci dacă aria fiecărei fețe este exact **`60 mm²`**, volumul decupat este 100% identic pe toate cele 6 fețe!
   - Așezați pe `Workplane` (lângă cub, într-un rând ordonat de la 1 la 6) cele 6 grupuri de paralelipipede (`Box`, toate cu **înălțimea de `2 mm`**):
     - **Fața 1** (1 bloc): `10 x 6 mm` -> `1 x 60 = 60 mm²`.
     - **Fața 2** (2 blocuri): `5 x 6 mm` fiecare -> `2 x 30 = 60 mm²`. Poziționați cele 2 blocuri pe diagonală, lăsând un spațiu clar între ele (`2 mm`), apoi grupați-le (`Ctrl + G`).
     - **Fața 3** (3 blocuri): `5 x 4 mm` fiecare -> `3 x 20 = 60 mm²`. Așezați-le ordonat (triunghi sau diagonală cu spațiu de `2 mm` între ele) și grupați-le (`Ctrl + G`).
     - **Fața 4** (4 blocuri): `5 x 3 mm` fiecare -> `4 x 15 = 60 mm²`. Așezați-le în 2 coloane x 2 rânduri (ca un 4 clasic) și grupați-le (`Ctrl + G`).
     - **Fața 5** (5 blocuri): `4 x 3 mm` fiecare -> `5 x 12 = 60 mm²`. Așezați 4 blocuri la colțuri și 1 în centru (ca un 5 clasic) și grupați-le (`Ctrl + G`).
     - **Fața 6** (6 blocuri): `5 x 2 mm` fiecare -> `6 x 10 = 60 mm²`. Așezați-le în 2 coloane x 3 rânduri (cu spațiu mic și egal între ele) și grupați-le (`Ctrl + G`).
   - **Verificare rapidă**: Fiecare dintre cele 6 grupuri trebuie să aibă o amprentă totală care încape confortabil în interiorul zonei plate a cubului de `20 x 20 mm` (adică cel mult `14 x 14 mm` per grup, ca să nu atingă marginile rotunjite ale cubului!).

3. **Învățarea Uneltei Magnet (`Cruise`, tasta `C`) & Lipirea Fețelor pe Cub**:
   - Selectați grupul **Fața 1**, apăsați tasta **`C`** (sau pictograma de **Magnet / Cruise** din bara de sus) și trageți punctul albastru de prindere direct peste fața de sus a cubului roșu!
   - Observați cum Tinkercad rotește și lipește **magnetic** grupul exact pe suprafața pe care treceți cursorul!
   - Repetați procedura cu unealta **`Cruise` (`C`)** pentru toate celelalte 5 grupuri, respectând **regula fețelor opuse = 7**:
     - `1` sus -> `6` jos;
     - `2` față -> `5` spate;
     - `3` stânga -> `4` dreapta.
   - Aliniați fiecare grup exact în centrul feței sale folosind `Align` (`L`) pe cele 2 axe ale feței respective (atenție: NU aliniați pe axa adâncimii, ca să nu trimiteți grupul în mijlocul cubului!).

4. **Scobirea Uniformă (Adâncime Exactă de `1 mm`) & Gruparea Finală**:
   - Acum toate cele 6 grupuri stau lipite la exteriorul cubului. Setați **`Snap Grid`** la **`1 mm`**.
   - Folosind tastele săgeți (sau săgeata neagră conică pe axa Z pentru fețele de sus și jos), împingeți fiecare grup exact **`1 mm` spre interiorul cubului** (la fel pentru toate cele 6 fețe, astfel încât fiecare față să fie decupată exact `60 mm² x 1 mm = 60 mm³`!).
   - Selectați toate cele 6 grupuri de simboluri și transformați-le în **`Hole`** (tasta `H`).
   - Selectați cubul + toate cele 6 grupuri `Hole` și grupați totul (`Ctrl + G`).
   - Schimbați culoarea zarului final în **Alb** (sau culoarea preferată) și rotiți camera 360° pentru a verifica toate cele 6 fețe!

#### Partea B: Setul de 4 Pioni Clasici (Folosind Unealta Magnet `Cruise`)

1. **Piesele Componente ale Unui Pion**:
   - Trageți pe plan cele 4 forme de bază pentru un pion stabil și ușor de printat fără suporturi:
     - **Baza inferioară**: un `Cylinder` plat de **`16 x 16 mm`**, înălțime **`2 mm`** (laturi `Sides = 64` pentru aspect neted).
     - **Treapta bazei**: un al doilea `Cylinder` de **`13 x 13 mm`**, înălțime **`2 mm`**.
     - **Corpul pionului**: un `Cone` cu diametrul bazei **`10 x 10 mm`**, înălțime **`14 mm`**.
     - **Capul pionului**: o `Sphere` de **`8 x 8 x 8 mm`**.

2. **Asamblarea Pionului cu `Cruise` (`C`) & `Align` (`L`)**:
   - Folosiți unealta **`Cruise` (`C`)** pentru a lipi magnetic treapta de `13 mm` exact deasupra bazei de `16 mm`, apoi `Cone`-ul deasupra treptei.
   - Așezați `Sphere`-a de `8 mm` în vârful conului și coborâți-o **`2 mm`** în jos pe axa Z astfel încât capul pionului să fie solid unit cu corpul (fără un gât prea subțire care s-ar putea rupe la printare!).
   - Selectați toate cele 4 forme, apăsați **`Align` (`L`)** și centrați-le pe **X** și **Y**, apoi grupați-le (`Ctrl + G`).

3. **Multiplicarea în Setul Clasic de 4 Culori**:
   - Selectați pionul grupat și folosiți **`Ctrl + D`** de 3 ori pentru a obține **4 pioni identici**.
   - Așezați-i frumos lângă zar și colorați-i în cele 4 culori clasice de joc de masă: **Roșu, Galben, Verde și Albastru**.

---

### Pasul 6: Lucru Practic Elevi & Personalizare (01:15 – 01:45)
- Elevii construiesc propriul zar echilibrat și setul de 4 pioni pe stațiile lor, exersând intens unealta Magnet (`Cruise`, tasta `C`).
- **Provocare creativă pentru elevii care termină mai repede**:
  - Personalizarea capului celor 4 pioni (de exemplu: o mică coroană, un diamant, o stea sau o cască în locul sferei clasice, păstrând baza stabilă);
  - Crearea unei mici tăvițe/suport de buzunar care ține zarul și cei 4 pioni la un loc.
- **Checklist Verificare Profesor (înainte de export)**:
  - [ ] Toate cele 6 fețe ale zarului respectă aria de `60 mm²` (`10x6`, `5x6` x2, `5x4` x3, `5x3` x4, `4x3` x5, `5x2` x6) și aceeași adâncime de scobire (`1 mm`).
  - [ ] Fețele opuse ale zarului dau suma **7** (`1-6`, `2-5`, `3-4`).
  - [ ] Găurile nu ating și nu taie marginile rotunjite ale cubului.
  - [ ] Capul fiecărui pion intră ferm (`~2 mm`) în vârful conului, fără să plutească.
  - [ ] Zarul și cei 4 pioni sunt așezați separat și plat pe `Workplane` (`Z = 0`, tasta `D`).

---

### Pasul 7: Joc Quiz Kahoot / Evaluare Interactivă (01:45 – 01:55)
Profesorul lansează jocul Kahoot folosind cele 12 întrebări teoretice din `quiz.md` (despre apariția jocurilor de masă, cele mai populare board games, istoria zarului, originea celor 4 pioni colorați și fizica centrului de masă al zarului). După fiecare rundă, profesorul citește scurt explicația pedagogică.

---

### Pasul 8: Salvare, Pregătire Bambu Studio & Fotografie de Grup (01:55 – 02:00)
- Elevii redenumesc proiectul: `3DS2.12_ZarSiPioni_NumeElev`.
- Exportă proiectul în format `.STL` (sau separat: zarul și setul de pioni, pentru imprimare în culori diferite).
- **Notă Tehnică pentru Profesor în Bambu Studio**:
  1. Pentru ca zarul să fie **cu adevărat echilibrat fizic** și în interior, setați pentru zar o umplere simetrică: **`Sparse infill pattern: Gyroid`** (sau `Cubic`) la `30%` sau **`100%` infill** (fiind un cub mic de `20 mm`, printarea la `100%` sau `30% Gyroid` durează doar câteva minute și garantează densitate uniformă).
  2. Folosiți înălțime de strat **`0.16 mm`** (sau `0.20 mm`) pentru ca simbolurile fine de pe fața `6` (`5 x 2 mm`) să iasă clare și curate.
  3. Dacă aveți **Bambu Lab A1 Combo (AMS lite)**, puteți printa cei 4 pioni pe același platou folosind **Print Sequence: By Object** (dacă sunt spațiați suficient) pentru a economisi filament și timp la schimbarea celor 4 culori!
- **Încheiere**: Fotografie de grup cu **Fidget Joystick-urile** din Lecția 11 și anunțarea surprizei: la Lecția 13 fiecare elev își va primi propriul zar echilibrat și setul de 4 pioni pentru a testa aruncările!
