# Analiza Pre-Mortem a Riscurilor Pedagogice & Tehnice: Lecția 11 [3DS2.11]

Acest document reprezintă analiza preventivă a riscurilor tehnice, mecanice și pedagogice pentru instructorul cursului **3D School Start** (10–12 ani) în cadrul Lecției 11 (*Secretele Arcurilor Printate 3D & Fidget Joystick*). Documentul este destinat exclusiv analizei și pregătirii profesorului.

---

## 1. Riscuri Tehnice & Puncte Critice de Modelare 3D

### Risc 1: Spirele Arcului se Ating sau Fuzionează la Imprimarea 3D
- **Descriere**: Atunci când elevii desenează arcul spiralat cu unealta `Sketch` (*Smooth Curve*, grosime **2 mm**), este foarte frecvent să apropie prea mult două spire vecine. Chiar dacă pe ecran pare că există un fir subțire de spațiu, la printarea cu duza de 0.4 mm (cu expansiune termică a plasticului PLA), spirele aflate sub 0.6–0.8 mm distanță se sudează între ele. Rezultatul este un disc solid care nu se mai îndoaie deloc.
- **Soluție / Safeguard Pedagogic**:
  - Stabiliți o regulă vizuală simplă: între două linii vecine ale spiralei trebuie să încapă lejer cel puțin o grosime întreagă de linie (minimum 1.5–2 mm spațiu liber de aer).
  - Verificați obligatoriu modelul în modul **Preview** din Bambu Studio: orice „punte” portocalie între două spire arată o sudură care trebuie corectată înainte de print.

### Risc 2: Capetele Spiralei Nu Pătrund în Nucleul Central sau în Inelul Exterior
- **Descriere**: Dacă elevul oprește curba `Smooth Curve` chiar la marginea cilindrului central sau a inelului exterior (sau la 0.2 mm distanță de ele), la gruparea în Tinkercad (`Ctrl + G`) piesa poate părea întreagă de la distanță, dar în Bambu Studio spirala va fi feliată ca un element separat și se va desprinde imediat ce elevul apasă pe joystick.
- **Soluție / Safeguard Pedagogic**:
  - Demonstrați la proiector regula suprapunerii (*overlap*): punctul de start al curbei `Smooth Curve` se pune **în interiorul** cilindrului central, iar punctul final se trage **în interiorul** peretelui inelului exterior.

### Risc 3: Grosimea Greșită a Liniei `Sketch` (Prea Subțire sau Prea Groasă)
- **Descriere**: Dacă un elev uită să seteze `Stroke` la **2 mm** (lăsând o linie subțire de 0.5–1 mm), slicer-ul poate omite complet porțiuni ale spiralei sau brațul se va rupe la prima atingere. Invers, dacă linia este de 3.5–4 mm, plasticul PLA devine mult prea rigid și fie nu se înclină, fie trosnește brusc.
- **Soluție / Safeguard Pedagogic**:
  - Verificați la fiecare stație cei doi parametri obligatorii ai arcului: **`Stroke = 2 mm`** și **`Height = 3 mm`**.
  - În Bambu Studio, activați **`Wall generator: Arachne`** pentru ca linia curbă de 2 mm să fie umplută cu pereți continui și uniformi pe toată lungimea ei.

### Risc 4: Gulerul Conic (*Beveled Collar*) Blochează Spirele Arcului
- **Descriere**: Dacă gaura decupată din conul superior este prea mică sau nu este aliniată concentric (`Align` -> `L`), marginea inferioară a gulerului se va suprapune peste ultima spiră a arcului, lipind-o de margine și anulând o mare parte din flexibilitatea joystick-ului.
- **Soluție / Safeguard Pedagogic**:
  - Înainte de a grupa gulerul conic cu arcul spiralat, rotiți camera direct de sus (*Top View*, modul *Orthographic / Flat View*) și verificați ca toate spirele mobile să fie complet vizibile prin deschiderea centrală a gulerului.

### Risc 5: Exportarea Celor 2 Piese Lipite Una de Alta sau Plutind în Aer
- **Descriere**: După ce elevii testează vizual cum se așază ansamblul portocaliu pe cupa verde de bază, mulți uită să le separe din nou pe `Workplane` (sau lasă una dintre piese ridicată la `Z > 0`). Dacă sunt exportate suprapuse, imprimanta le va suda într-un singur bloc imobil sau va printa în aer (*spaghetti*).
- **Soluție / Safeguard Pedagogic**:
  - Impuneți verificarea din profil (*Front View*) la finalul orei: ambele piese trebuie să fie **separate una lângă alta** și să atingă perfect planul albastru (`Z = 0`, tasta `D` pentru *Drop to Workplane*).

### Risc 6: Îmbinarea Prea Strânsă sau Prea Largă Între Ansamblul Joystick și Cupa de Bază
- **Descriere**: Deoarece Fidget Joystick-ul se printează în **2 piese separate**, diferența mică de diametru dintre marginea inferioară a ansamblului superior și pragul interior al cupei de bază decide dacă piesele se fixează ferm sau cad una din alta.
- **Soluție / Safeguard Pedagogic**:
  - Folosiți cu strictețe cotele verificate din modelul de referință Tinkercad linkat în `README.md`.
  - Dacă la un lot de filament îmbinarea iese ușor largă, o picătură mică de adeziv pe marginea exterioară (niciodată pe spire!) rezolvă definitiv montajul; dacă iese prea strânsă, o scalare de +1% doar pe cupa de bază în Bambu Studio corectează toleranța.

---

## 2. Riscuri Pedagogice & Dinamica Clasei

### Risc 7: Frustrarea la Desenarea Curbei `Smooth Curve` în `Sketch`
- **Descriere**: Copiii de 10–12 ani obișnuiți cu forme geometrice predefinite pot avea dificultăți inițiale cu punctele de control ale uneltei `Smooth Curve`, rezultând spirale strâmbe, asimetrice sau întortocheate.
- **Soluție / Safeguard Pedagogic**:
  - Demonstrați desenarea spiralei în doar 6–8 click-uri rare, plasate în cruce (sus, dreapta, jos, stânga, tot mai larg), lăsând unealta `Smooth Curve` să rotunjească automat traseul.
  - Încurajați elevii: dacă prima spirală nu arată curat, este mult mai rapid să o șteargă și să dea 6 click-uri noi decât să tragă de zeci de noduri strâmbe.

### Risc 8: Distragerea cu Brelocurile din Lecția 10 în Timpul Teoriei
- **Descriere**: După asamblarea brelocurilor cu rotițe dințate din Lecția 10 la Pasul 1, elevii au tendința naturală de a se juca cu ele sub bancă pe toată durata prezentării despre arcuri.
- **Soluție / Safeguard Pedagogic**:
  - După testul de 2 minute al brelocurilor, folosiți regula „Parcarea Jucăriilor”: toate brelocurile se așază în colțul din dreapta-sus al mesei pe durata prezentării și revin în mâinile elevilor la pauză și la fotografia de grup.

---

## 3. Lista Rapidă de Verificare pentru Profesor (Quick Verification Checklist)

- [ ] Brelocurile *Dual-Gear Sandwich* din Lecția 10 sunt printate (scalate la 70%) și inelele metalice sunt pregătite.
- [ ] Modelul Tinkercad de referință (cu cotele exacte) este deschis într-un tab pregătit.
- [ ] Un pix cu buton (arc de compresiune) și un arc de tracțiune / elastic sunt pe catedră pentru experimentul introductiv.
- [ ] Mostra fizică de Fidget Joystick (printată în 2 piese) este testată și gata de pasat prin clasă.
- [ ] În Bambu Studio, `Wall generator: Arachne` este activat și spiralele de 2 mm sunt verificate în tab-ul **Preview** înainte de printarea lotului.
