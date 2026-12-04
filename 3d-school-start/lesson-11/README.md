# Lecția 11 [3DS2.11]: Fabrica de Jucării – Secretele Arcurilor Printate 3D & Fidget Joystick

## 1. Informații Generale despre Lecție & Întrebări Esențiale

- **Cod Lecție**: `3DS2.11`
- **Grupa de Vârstă**: 10–12 ani (Nivel Start)
- **Durata Totală**: 120 minute (2 ore didactice)
- **Modulul**: Modulul 2 – Fabrica de Jucării
- **Proiectul Practic**: **3D-Printed Fidget Joystick** – o jucărie mecanică de buzunar compusă din **2 piese separate** printate 3D: ansamblul superior format dintr-un **arc spiralat plan** (*planar spiral spring* desenat cu unealta `Sketch` – *Smooth Curve*), un joystick ergonomic cu adâncitură concavă pentru deget și un guler înclinat (*beveled collar*), montate pe o **cupă de bază cu prag interior** (*stepped base cup*) care oferă spațiul gol necesar dedesubt pentru ca arcul să se îndoaie și să se încline liber la 360°.
- **Întrebări Esențiale**:
  1. *Cum stochează și eliberează energia un arc și care este diferența dintre deformarea elastică și deformarea permanentă?*
  2. *Care este diferența practică dintre un arc de compresiune (compression spring) și un arc de tracțiune (extension spring) în obiectele din viața de zi cu zi?*
  3. *Cum poate un material rigid precum plasticul PLA să funcționeze ca un arc real într-un mecanism elastic (compliant mechanism) printat 3D?*
  4. *De ce are nevoie un Fidget Joystick cu arc spiralat plan de o cupă de bază goală dedesubt pentru a se putea înclina și apăsa corect?*

### 🔗 Resurse & Linkuri Utile
- **Prezentare Interactivă**: https://docs.google.com/presentation/d/1OfDsJZv1ce_WXtwD697yTimMbnEQncly_vlYQS3TPDQ/edit?usp=sharing
- **Quiz Kahoot**: https://create.kahoot.it/details/2342dc26-a355-4876-9039-20b2ed0a7709
- **Model Tinkercad (Referință Dimensiuni)**: https://www.tinkercad.com/things/aIIB2VJLrmg-3ds-211

---

## 2. Pregătirea Lecției (Checklist Profesor)

### Software & Conturi Digitale
- [ ] **Tinkercad Classroom**: Proiectați codul clasei pe tablă și asigurați-vă că toți elevii se pot conecta rapid cu nickname-urile lor.
- [ ] **Modelul de Referință Tinkercad**: Deschideți linkul modelului de referință din secțiunea *Resurse & Linkuri Utile* într-un tab separat pentru a prelua și proiecta elevilor cotele exacte ale inelului exterior, nucleului central, joystick-ului, gulerului conic și cupei de bază.
- [ ] **Verificare Unealtă `Sketch` (Smooth Curve)**: Verificați în Tinkercad funcționarea modului de linie curbă lină (*Smooth Curve*) din `Sketch`, setarea grosimii liniei (`Stroke` = **2 mm**) și înălțimea de **3 mm**.
- [ ] **Tab-uri Pregătite**: Prezentarea interactivă (`presentation_interactive.md`) deschisă pe ecranul mare și jocul Kahoot (`quiz.md`) pregătit în fundal.
- [ ] **Bambu Studio**: Profil configurat pentru duză de 0.4 mm, înălțime strat 0.20 mm, **Wall Generator: Arachne** (recomandat pentru a felia curat brațele subțiri de 2 mm ale arcului spiralat fără goluri interne).

### Hardware & Imprimante 3D (Bambu Lab A1 / A1 Combo)
- [ ] **Colectarea Modelelor din Lecția 10**: Toate brelocurile mecanice *Dual-Gear Sandwich Keychain* din Lecția 10 sunt printate la scalarea de 70%, curățate de pe platou și pregătite pentru fiecare elev.
- [ ] **Imprimantă Pregătită**: Bambu Lab A1 calibrată, platou curat și două role de filament PLA în culori contrastante (de exemplu portocaliu pentru ansamblul joystick-arc și verde pentru cupa de bază).

### Materiale Fizice în Clasă
- [ ] **Inele Metalice de Breloc (Keyring)**: Pentru asamblarea finală a brelocurilor cu rotițe dințate din Lecția 10.
- [ ] **Mostre Fizice de Arcuri**: Un pix cu buton (arc metalic de compresiune) și un arc de tracțiune (sau un elastic / cârlig cu arc) pentru demonstrația tactilă de la începutul teoriei.
- [ ] **Mostră Demonstrativă Fidget Joystick**: Un Fidget Joystick gata printat în 2 piese (partea de sus cu arc spiralat + cupa de bază), astfel încât elevii să simtă pe viu elasticitatea plasticului PLA și cursa la 360°.

---

## 3. Planul de Lecție Minut cu Minut (Timeline Operațional)

| Interval | Etapă | Activitate Principală |
| :--- | :--- | :--- |
| **00:00 – 00:10** | **Pasul 1: Colectare & Asamblare** | Înmânarea brelocurilor *Dual-Gear Sandwich* din Lecția 10; montarea inelelor metalice și testul rotițelor. |
| **00:10 – 00:20** | **Pasul 2: Lansare Print & Intro Arcuri** | Pornirea printului demonstrativ pe Bambu Lab A1; experiment scurt cu arcul de pix vs. arcul din plastic 3D. |
| **00:20 – 00:40** | **Pasul 3: Prezentare Interactivă** | Citire pe roluri din `presentation_interactive.md`: elasticitate, compresiune vs. tracțiune, *compliant mechanisms*. |
| **00:40 – 00:50** | **Pasul 4: Pauză & Conectare** | Pauză activă de 10 minute, prezență și logare în Tinkercad Classroom. |
| **00:50 – 01:15** | **Pasul 5: Demonstrație Live Profesor** | Modelarea în Tinkercad a celor 2 piese: arcul spiralat cu `Sketch` (Smooth Curve), joystick-ul, gulerul și cupa de bază. |
| **01:15 – 01:45** | **Pasul 6: Lucru Practic Elevi** | Elevii construiesc propriul Fidget Joystick pe stațiile lor; profesorul verifică spirala și toleranțele cupei. |
| **01:45 – 01:55** | **Pasul 7: Quiz Kahoot** | Jocul celor 12 întrebări teoretice din `quiz.md` (arcuri, elasticitate și mecanisme din plastic 3D). |
| **01:55 – 02:00** | **Pasul 8: Salvare & Fotografie** | Denumirea proiectelor, export STL în 2 piese separate și fotografia de grup cu brelocurile din Lecția 10. |

---

## 4. Detalierea Fiecărei Etape de Curs

### Pasul 1: Colectarea Modelelor din Lecția 10 & Asamblarea Brelocului (00:00 – 00:10)
- Elevii primesc piesele printate ale brelocului mecanic *Dual-Gear Sandwich Keychain* din Lecția 10 (scalate la 70% pe Bambu Lab A1).
- Fiecare elev așază cele două rotițe dințate pe axele plăcii inferioare, închide placa superioară și trece inelul metalic de breloc prin orificiul comun al ambelor plăci.
- Elevii testează rotirea cu degetul mare și observă pe viu contra-rotația și diferența de viteză dintre roata mare și roata mică.
- Profesorul face trecerea către tema nouă: până acum am creat mișcare prin piese separate care se rotesc cu joc mecanic (*clearance*); astăzi descoperim cum putem obține mișcare și revenire elastică **fără balamale și fără metal**, îndoind chiar plasticul!

---

### Pasul 2: Pregătirea Printării & Introducerea în Lumea Arcurilor (00:10 – 00:20)
- Profesorul pornește printul demonstrativ al unui Fidget Joystick (sau al lotului pregătit) pe Bambu Lab A1, atrăgând atenția asupra celor **2 piese separate** așezate plat pe platoul imprimantei.
- **Experimentul de 3 minute de la catedră**:
  - Profesorul desface un pix cu buton și scoate arcul metalic mic din interior: *„Ce se întâmplă când îl apăsăm? Se strânge și ne împinge degetul înapoi. Acesta este un arc de compresiune.”*
  - Apoi arată o bandă elastică sau un arc de tracțiune și îl întinde: *„Acesta se opune când tragem de el. Este un arc de tracțiune.”*
  - La final, profesorul dă din mână în mână mostra de **Fidget Joystick printat 3D** din plastic PLA și întreabă clasa: *„Plasticul PLA este tare și rigid. Atunci cum reușește joystick-ul acesta să se încline în toate direcțiile și să sară singur înapoi în centru?”*

---

### Pasul 3: Descoperirea Noii Teme & Prezentarea Interactivă (00:20 – 00:40)
Se parcurg cele 5 slide-uri din `presentation_interactive.md`. Elevii citesc pe rând, cu voce tare, propozițiile numerotate de pe ecran, iar profesorul completează cu scurte discuții practice.

Concepte esențiale fixate în această etapă:
1. **Elasticitatea și Energia Elastică**: Un arc stochează energia mecanică atunci când îl deformăm și o eliberează pentru a reveni la forma inițială. Dacă depășim limita materialului, apare deformarea plastică (*permanent deformation*) — obiectul rămâne strâmb sau se rupe.
2. **Arcuri de Compresiune (*Compression Springs*)**: Proiectate să fie apăsate și comprimate (pixuri, amortizoare de bicicletă/mașină, saltele, taste mecanice).
3. **Arcuri de Tracțiune (*Extension Springs*)**: Proiectate să fie întinse prin tragere (trambuline, uși cu închidere automată, cântare cu arc).
4. **Arcuri din Plastic 3D & *Compliant Mechanisms***: Chiar dacă plasticul PLA pare rigid într-un bloc gros, atunci când îl modelăm ca un braț subțire și lung — cum este un **arc spiralat plan (*planar spiral spring*)** — geometria îi permite să se îndoaie repetat fără balamale sau piese metalice.
5. **Orientarea Straturilor (*Print Orientation*) și Oboseala Materialului (*Creep*)**: Un arc spiralat trebuie printat culcat plat pe platou, astfel încât firele continue de plastic să urmărească curba spiralei pe toată lungimea ei. Dacă ar fi printat vertical, s-ar rupe imediat între straturi. De asemenea, dacă ținem un arc din PLA îndoit ore întregi, materialul „uită” parțial forma inițială (*creep*).

---

### Pasul 4: Pauză Scurtă & Prezență (00:40 – 00:50)
Pauză de 10 minute pentru mișcare, hidratare, verificarea prezenței și logarea în Tinkercad Classroom.

---

### Pasul 5: Demonstrația Profesorului în Tinkercad (00:50 – 01:15)
Profesorul deschide proiectul de referință din secțiunea *Resurse & Linkuri Utile* pentru a consulta și afișa cotele exacte ale fiecărei forme, apoi construiește pas cu pas cele **2 piese separate** ale Fidget Joystick-ului în fața clasei.

> [!NOTE]
> **Referință pentru Dimensiuni**: Pentru toate cotele exacte nemarcate numeric mai jos (diametrele inelului exterior, ale nucleului central, ale joystick-ului, ale gulerului conic și ale cupei de bază), profesorul deschide modelul de referință din linkul *Model Tinkercad (Referință Dimensiuni)* din Secțiunea 1 și preia dimensiunile direct din inspectorul Tinkercad. Parametrii cheie confirmați ai arcului sunt: unealta **`Sketch` -> `Smooth Curve`**, grosimea liniei (`Stroke`) de **2 mm** și înălțimea de **3 mm**.

#### Piesa 1: Ansamblul Superior (Arc Spiralat Plan + Joystick Ergonomic + Guler Înclinat)

1. **Inelul Exterior & Nucleul Central al Arcului**:
   - Trageți pe plan un `Tube` (inelul exterior al arcului) și un `Cylinder` solid (nucleul central unde se va monta joystick-ul), folosind diametrele din modelul de referință Tinkercad și înălțimea de **3 mm**.
   - Aliniați-le concentric folosind unealta `Align` (tasta `L`, centru pe X și centru pe Y).

2. **Desenarea Arcului Spiralat cu `Sketch` (`Smooth Curve`)**:
   - Selectați unealta **`Sketch`** din meniul de forme și alegeți modul **`Smooth Curve`** (curbă lină).
   - Setați grosimea liniei (`Stroke`) la exact **2 mm**.
   - Porniți curba din interiorul nucleului central și trasați o spirală lină cu aproximativ 2 spire complete până intrați ușor în peretele inelului exterior.
   - **Regulă critică de verificat vizual**: spirele NU trebuie să se atingă între ele (lăsați un spațiu clar de aer între ture ca să nu se lipească la printare), dar capetele spiralei trebuie să pătrundă solid atât în cilindrul central, cât și în inelul exterior!
   - Ieșiți din modul `Sketch`, setați înălțimea spiralei la **3 mm** (identică cu inelul și nucleul) și grupați cele trei elemente (`Ctrl + G`). Obțineți arcul spiralat plan complet!

3. **Construcția Joystick-ului Ergonomic (Tijă + Cap + Adâncitură Concavă)**:
   - Trageți un `Cylinder` vertical (tija/axul joystick-ului), un `Cone` întors cu vârful în jos (sau baza lărgită a capului) și o `Sphere` solidă pentru partea superioară, conform dimensiunilor din modelul de referință Tinkercad.
   - Pentru ca degetul mare să stea confortabil fără să alunece, adăugați o `Sphere` de tip **Hole** poziționată deasupra capului joystick-ului și aliniată central (`L`), astfel încât să scobească o adâncitură concavă lină (*thumb dish*).
   - Aliniați ansamblul joystick-ului exact în centrul nucleului arcului spiralat (`L`) și grupați totul (`Ctrl + G`).

4. **Gulerul Înclinat (*Beveled Collar*)**:
   - Trageți un `Cone` solid (cu baza de același diametru ca inelul exterior al arcului, conform modelului de referință Tinkercad).
   - Decupați centrul și vârful conului folosind o `Sphere` (și/sau un `Cylinder`) de tip **Hole** centrată cu `Align` (`L`), apoi grupați (`Ctrl + G`) pentru a obține un guler conic gol la mijloc, cu margine exterioară înclinată și elegantă.
   - Ridicați gulerul pe axa Z la **3 mm** (exact deasupra marginii exterioare a arcului spiralat), aliniați-l concentric cu arcul (`L`) și grupați întreaga Piesă 1 (`Ctrl + G`).
   - *Atenție*: verificați ca gaura gulerului să fie suficient de largă încât să nu atingă și să nu blocheze spirele arcului!

#### Piesa 2: Cupa de Bază cu Prag Interior (*Stepped Base Cup*)

1. **De Ce Avem Nevoie de Cupa de Bază?**:
   - Dacă așezăm arcul spiralat direct pe masă, joystick-ul nu se poate apăsa în jos și nu se poate înclina liber. Cupa de bază ridică arcul și creează o cameră goală dedesubt pentru cursă completă.
2. **Construcția Cupei de Bază (Separata pe Plan)**:
   - Lângă Piesa 1 (nu lipită de ea, ci separat pe `Workplane`!), construiți baza din 3 forme simple conform dimensiunilor din modelul de referință Tinkercad:
     - Un disc plat jos (`Cylinder` subțire) care formează fundul cupei;
     - Un `Tube` exterior mai înalt care formează peretele exterior al carcasei;
     - Un al doilea `Tube` interior (sau prag/bordură interioară) pe care se va sprijini marginea exterioară a arcului spiralat, lăsând centrul complet gol dedesubt.
   - Aliniați concentric cele trei forme (`Align` -> `L`) și grupați-le (`Ctrl + G`) într-o culoare contrastantă (de exemplu verde).
   - **Verificare finală de potrivire**: Mutați temporar Piesa 1 deasupra Piesei 2 pentru a verifica vizual că marginea arcului stă pe pragul cupei, apoi **separați-le din nou una lângă alta pe `Workplane` la `Z = 0`**, pregătite pentru printare ca **2 piese separate**!

---

### Pasul 6: Lucru Practic Elevi & Personalizare (01:15 – 01:45)
- Elevii modelează propriul Fidget Joystick pe stațiile lor, urmând etapele demonstrate și consultând cotele afișate de profesor din modelul de referință.
- **Opțiuni de personalizare pentru elevii rapizi**:
  - Gravarea inițialelor pe fundul sau pe peretele exterior al cupei de bază;
  - Adăugarea unui mic inel lateral (*keychain loop*) pe cupa de bază pentru a transforma joystick-ul într-un breloc;
  - Alegerea combinației de culori pentru cele 2 piese (de exemplu cupă neagră + joystick neon).
- **Checklist Verificare Profesor (înainte de export)**:
  - [ ] Spirala este trasată cu `Sketch` (*Smooth Curve*), grosime **2 mm**, înălțime **3 mm**.
  - [ ] Spirele NU se ating între ele și intră ferm atât în cilindrul central, cât și în inelul exterior.
  - [ ] Gulerul conic de deasupra nu atinge spirele mobile ale arcului.
  - [ ] Cele **2 piese** (ansamblul joystick + cupa de bază) sunt **separate**, așezate ambele plat pe `Workplane` (`Z = 0`), fără să plutească în aer.

---

### Pasul 7: Joc Quiz Kahoot / Evaluare Interactivă (01:45 – 01:55)
Profesorul pornește jocul Kahoot folosind cele 12 întrebări teoretice din `quiz.md` (despre elasticitate, arcuri de compresiune și tracțiune, mecanisme elastice din plastic 3D, orientarea straturilor și oboseala materialului). După fiecare întrebare, profesorul citește scurt explicația pedagogică pentru consolidare.

---

### Pasul 8: Salvare, Pregătire Bambu Studio & Fotografie de Grup (01:55 – 02:00)
- Elevii redenumesc proiectul: `3DS2.11_FidgetJoystick_NumeElev`.
- Exportă proiectul în format `.STL` (cu cele **2 piese separate** așezate pe plan).
- **Notă Tehnică pentru Profesor în Bambu Studio**:
  1. Importați fișierele STL și verificați ca ambele piese să stea cu baza plată pe platou.
  2. Activați **`Wall generator: Arachne`** (în fila *Quality*) pentru ca linia spiralată de **2 mm** să fie printată cu pereți continui și rezistenți, fără întreruperi.
  3. Verificați obligatoriu tab-ul **Preview** după feliere (*Slice Plate*): asigurați-vă că spirele nu fuzionează între ele și că au cel puțin 2–3 pereți continui de la centru până la margine.
  4. Dacă printați cu AMS lite sau pe două platouri, puteți aloca culori diferite pentru ansamblul joystick-ului și cupa de bază.
- **Încheiere**: Fotografie de grup cu brelocurile mecanice *Dual-Gear Sandwich* asamblate din Lecția 10 și anunțarea surprizei: la Lecția 12 fiecare elev își va primi și testa propriul Fidget Joystick printat 3D!
