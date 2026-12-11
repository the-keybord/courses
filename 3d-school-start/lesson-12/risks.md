# Analiza Pre-Mortem a Riscurilor Pedagogice & Tehnice: Lecția 12 [3DS2.12]

Acest document reprezintă analiza preventivă a riscurilor tehnice, matematice și pedagogice pentru instructorul cursului **3D School Start** (10–12 ani) în cadrul Lecției 12 (*Istoria Jocurilor de Masă, Zarul Echilibrat & Setul de 4 Pioni*). Documentul este destinat exclusiv analizei și pregătirii profesorului.

---

## 1. Riscuri Tehnice & Puncte Critice de Modelare 3D

### Risc 1: Grupurile de Găuri Rămân Lipite la Exterior în Loc să Fie Împinse în Cub
- **Descriere**: Atunci când elevii folosesc unealta Magnet (`Cruise`, tasta `C`), grupurile de simboluri se lipesc automat **pe suprafața exterioară** a cubului. Dacă un elev le transformă imediat în `Hole` și apasă `Ctrl + G` fără să le împingă mai întâi `1 mm` spre interior, găurile nu intersectează cubul și nu taie absolut nimic — zarul rămâne un cub roșu complet neted!
- **Soluție / Safeguard Pedagogic**:
  - Demonstrați clar regula celor 3 pași: **1) Lipești pe față (`Cruise` / `C`) -> 2) Împingi `1 mm` înăuntru (`Snap Grid = 1 mm`) -> 3) Faci `Hole` (`H`) și `Group` (`Ctrl + G`)**.
  - Rugați elevii să verifice vizual din lateral că jumătate din blocul de `2 mm` a intrat în interiorul cubului roșu înainte de a aplica `Hole`.

### Risc 2: Lipirea Strâmbă pe Marginile Rotunjite (`Bevel`) cu Unealta `Cruise`
- **Descriere**: Deoarece cubul de `20 x 20 x 20 mm` are marginile rotunjite (`Radius = 2`), dacă elevul trage grupul cu `Cruise` (`C`) prea aproape de colț sau de muchia curbată, unealta magnetică va înclina brusc simbolurile la 45° după curba marginii, făcând alinierea ulterioară dificilă.
- **Soluție / Safeguard Pedagogic**:
  - Învățați elevii să ducă cursorul **exact în mijlocul feței plate** a cubului atunci când folosesc `Cruise`, apoi să folosească `Align` (`L`) doar pe cele 2 axe ale feței respective (niciodată pe axa de adâncime!).
  - Alternativ, reamintiți-le că pentru fața de jos (`6`) pot roti temporar cubul cu 180° sau pot privi de dedesubt cu `Orbit`, astfel încât să vadă exact centrul feței.

### Risc 3: Greșeli de Calcul la Aria Celor 6 Fețe (`60 mm²`) sau Amprentă Prea Mare
- **Descriere**: Elevii pot greși dimensiunile unei fețe (de exemplu, lasă `5 x 4` în loc de `5 x 2` la fața `6`) sau pot împrăștia blocurile prea mult, încât grupul de 5 sau 6 blocuri să depășească zona plată de `16 x 16 mm` a cubului rotunjit și să taie colțurile zarului.
- **Soluție / Safeguard Pedagogic**:
  - Scrieți clar pe tablă tabelul simplu al celor 6 fețe (`60 mm²` fiecare):
    - **1**: `10 x 6` | **2**: `5 x 6` | **3**: `5 x 4` | **4**: `5 x 3` | **5**: `4 x 3` | **6**: `5 x 2` (toate cu înălțimea `2 mm`).
  - Verificați vizual ca niciun grup să nu fie mai lat de `14 x 14 mm` înainte de a-l lipi pe cub.

### Risc 4: Nerespectarea Regulii Fețelor Opuse = 7
- **Descriere**: În graba de a lipi toate cele 6 grupuri pe cub, mulți elevi pun `1` lângă `6` sau `2` opus lui `3`, pierzând regula clasică a zarurilor moderne (`1 + 6 = 7`, `2 + 5 = 7`, `3 + 4 = 7`).
- **Soluție / Safeguard Pedagogic**:
  - Înainte de a transforma grupurile în `Hole`, faceți o verificare rapidă de 10 secunde în clasă: „Cine are 1 sus, verifică să aibă 6 jos; cine are 2 în față, verifică 5 în spate; 3 la stânga, 4 la dreapta!”.

### Risc 5: Capul Pionului (`Sphere`) Plutește sau Are Gât Prea Subțire
- **Descriere**: Dacă elevul așază sfera exact pe vârful ascuțit al conului folosind `Cruise`, punctul de contact dintre con și sferă va fi microscopic (sub `0.5 mm`). La printarea 3D, capul pionului se va rupe imediat la prima atingere.
- **Soluție / Safeguard Pedagogic**:
  - Insistați pe coborârea sferei cu **`2 mm` în interiorul vârfului conului** (sau tăierea ușoară a vârfului) pentru a crea un gât solid de cel puțin `3–4 mm` diametru.

### Risc 6: Dezechilibrul Intern al Zarului Cauzat de Umplerea (`Infill`) din Slicer
- **Descriere**: Chiar dacă geometria exterioară este perfect echilibrată (`60 mm²` pe fiecare față), dacă zarul este printat în Bambu Studio cu un `infill` asimetric (cum ar fi `Grid` sau `Rectilinear` la procent mic), distribuția neuniformă a liniilor din interior poate deplasa ușor centrul de masă.
- **Soluție / Safeguard Pedagogic**:
  - În Bambu Studio, setați pentru zaruri **`Sparse infill pattern: Gyroid`** (sau `Cubic`) la `30%`, sau chiar **`100%` infill** (un cub de `20 mm` consumă foarte puțin plastic și devine un zar greu, plăcut în mână și 100% uniform!).

---

## 2. Riscuri Pedagogice & Dinamica Clasei

### Risc 7: Consumul Excesiv de Timp la Aranjarea Celor 6 Fețe ale Zarului
- **Descriere**: Construirea celor `1 + 2 + 3 + 4 + 5 + 6 = 21` de paralelipipede, dimensionarea lor exactă și lipirea lor pe toate cele 6 fețe poate lua mai mult de 25 de minute pentru elevii mai lenți, lăsând prea puțin timp pentru cei 4 pioni.
- **Soluție / Safeguard Pedagogic**:
  - Învățați-i să lucreze inteligent cu duplicarea (`Ctrl + D`): odată ce au creat un bloc de `5 x 2 mm` pentru fața 6, îl duplică de 5 ori în câteva secunde în loc să tragă 6 cuburi noi din meniu!
  - Fixați un reper clar de timp la minutul `01:30`: toți elevii trec la modelarea pionului (care durează sub 5 minute și se multiplică instantaneu x4 cu `Ctrl + D`).

### Risc 8: Distragerea cu Fidget Joystick-urile din Lecția 11
- **Descriere**: Fidget Joystick-urile primite la Pasul 1 sunt extrem de atractive tactil, iar elevii pot fi tentați să le apese sub bancă în timpul prezentării și al demonstrației.
- **Soluție / Safeguard Pedagogic**:
  - Aplicați ferm regula „Parcarea Jucăriilor” după cele 3 minute de testare din Pasul 1: toate joystick-urile stau parcate în colțul mesei până la pauză și la fotografia de grup de la final.

---

## 3. Lista Rapidă de Verificare pentru Profesor (Quick Verification Checklist)

- [ ] Fidget Joystick-urile din Lecția 11 (2 piese separate) sunt printate și pregătite pentru fiecare elev.
- [ ] Un zar clasic fizic și 4 pioni colorați (roșu, galben, verde, albastru) sunt pe catedră pentru demonstrația introductivă.
- [ ] Tabelul ariilor egale (`60 mm²`: `10x6`, `5x6`, `5x4`, `5x3`, `4x3`, `5x2`, înălțime `2 mm`) este pregătit pentru a fi scris pe tablă.
- [ ] Unealta Magnet (`Cruise`, tasta `C`) a fost testată în Tinkercad înainte de oră.
- [ ] În Bambu Studio, profilul pentru zaruri folosește umplere simetrică (`Gyroid` / `Cubic` sau `100%`) și strat de `0.16 mm`–`0.20 mm`.
