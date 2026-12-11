# Lecția 15 [RBF2.15]: Workflow Profesional pe GitHub (`tak`), Arhitectura FPV & Control Dual-Radio (BLE + Wi-Fi)

---

## 1. Informații Generale & Întrebări Esențiale

- **Cod Lecție**: RBF2.15
- **Modul**: Infrastructură Inginerească (GitHub) & Teleoperare FPV (First-Person View)
- **Vârsta Țintă**: 11 – 15 ani (Nivelul 2 – Evolution)
- **Durată Totală**: 120 minute (2 ore)
- **Proiectul Practic**: Trecerea oficială la descărcarea programelor și fișierelor CAD din repository-ul GitHub **`tak`** (directorul `robot-factory-evolution`), configurarea și încărcarea firmware-ului **`FPV_Cam.ino`** pe modulul AI-Thinker ESP32-CAM (cu `ROBOT_ID` unic `1..16` pentru canale Wi-Fi separate fără router), alimentarea camerei pe șasiul RF 2.0 și pilotarea robotului prin **FPV Cockpit** (`START_FPV.bat` / `http://localhost:8080`) conectat simultan la **Wi-Fi (video live)** și **BLE (control `WASD`)**.

### Întrebări Esențiale:
1. Ce este **GitHub** și de ce îl folosesc programatorii și inginerii profesioniști în locul stick-urilor USB sau al fișierelor trimise pe chat?
2. Cum este organizat repository-ul nostru oficial **`tak / robot-factory-evolution`** și cum descărcăm corect codul, fișierele STEP și materialele fiecărei lecții?
3. Ce înseamnă **FPV (First-Person View)** și de ce separăm comunicația robotului în două canale radio distincte: **BLE** pentru comenzi `WASD` și **Wi-Fi SoftAP** pentru fluxul video?
4. Cum reușesc 16 roboți din aceeași sală să transmită video live simultan fără router Wi-Fi (canale 1, 5, 9, 13, putere TX redusă și rezoluție QVGA)?

### 🔗 Resurse & Linkuri Utile
- **Repository Oficial GitHub (`tak`)**: https://github.com/the-keybord/tak
- **Prezentare**: <URL>
- **Kahoot**: <URL>

---

## 2. Pregătirea Lecției (Checklist Profesor)

### Software & Configurare Digitală
- [ ] Repository-ul GitHub **`https://github.com/the-keybord/tak`** creat și populat cu directorul `robot-factory-evolution/` conținând kitul complet pentru Lecția 15 (`FPV_Cam/FPV_Cam.ino`, `RBFesp/`, `fpv-controller/index.html` și `fpv-controller/START_FPV.bat`).
- [ ] Arduino IDE instalat pe toate stațiile cu pachetul **`esp32 by Espressif Systems`** funcțional (plăcile `AI Thinker ESP32-CAM` și `ESP32 Dev Module` disponibile).
- [ ] Python 3 instalat pe laptopurile elevilor (necesar pentru `python -m http.server 8080` din `START_FPV.bat`), verificat cu `python --version`.
- [ ] Browser **Google Chrome** sau **Microsoft Edge** disponibil pe fiecare laptop (pentru suport nativ Web Bluetooth).
- [ ] Prezentarea interactivă (`presentation_interactive.md` / `index.html`) deschisă pe videoproiector și quiz-ul Kahoot (`quiz.md` / `quiz.xlsx`) pregătit.

### Hardware & Materiale Fizice pentru Clasă
- [ ] Cei 16 roboți **RF 2.0** cu firmware-ul **`RBFesp`** funcțional (control BLE `WASD` + senzor IR montat) și acumulatorii 2S Li-Ion 18650 încărcați (> 7.8V).
- [ ] 16 module **AI-Thinker ESP32-CAM (OV2640)** + plăci programatoare USB **`ESP32-CAM-MB`** (sau adaptoare FTDI cu cablu scurt de date micro-USB).
- [ ] Listă cu numerele alocate **`ROBOT_ID` (`1` până la `16`)** afișată la tablă, astfel încât fiecare elev să își cunoască ID-ul unic de Wi-Fi (`FPV_01` .. `FPV_16`) și să nu apară coliziuni.
- [ ] Alimentare curată de **5.0V** pregătită pe șasiu pentru ESP32-CAM (linie de 5V de pe regulatorul/placa de extensie + condensator `470 µF` recomandat, sau mini-powerbank 5V de test pentru a evita căderile de tensiune provocate de motoare).
- [ ] 4–6 jaloane sau cutii pentru mini-traseul de **Blind FPV Driving** (pilotaj privind exclusiv ecranul laptopului).

---

## 3. Desfășurarea Lecției (Minute-by-Minute Timeline)

| Interval | Etapă | Activitate Principală |
| :---: | :--- | :--- |
| **00:00 – 00:20** | **1. Prezentare Interactivă (4 Slide-uri)** | Citire pe roluri din `presentation_interactive.md`: ce este GitHub, hub-ul nostru `tak/robot-factory-evolution`, arhitectura FPV (BLE + Wi-Fi) și modulul ESP32-CAM (separarea plăcii USB). |
| **00:20 – 00:35** | **2. Explorarea GitHub `tak` & Descărcarea Kitului** | Accesarea `github.com/the-keybord/tak`, navigarea în `robot-factory-evolution`, descărcarea și dezarhivarea kitului FPV pe desktop. |
| **00:35 – 00:45** | **3. Pauză Scurtă & Alocare `ROBOT_ID`** | Pauză de 10 minute și atribuirea numerelor unice `ROBOT_ID` (1–16) pe tablă. |
| **00:45 – 01:10** | **4. Programarea ESP32-CAM (`FPV_Cam.ino`)** | Deschiderea `FPV_Cam.ino`, modificarea `#define ROBOT_ID`, setările `AI Thinker ESP32-CAM` + `Huge APP` + `PSRAM Enabled`, upload și verificare în Serial Monitor. |
| **01:10 – 01:30** | **5. Montaj 5V & Conectare Dual-Radio în Cockpit** | Alimentarea ESP32-CAM pe robot, conectarea Wi-Fi la `FPV_XX`, pornirea `START_FPV.bat` (`localhost:8080`), conectarea `Connect Camera` + `Connect BLE` în același tab. |
| **01:30 – 01:50** | **6. Provocarea Praktică: Blind FPV Driving** | Pilotarea robotului printre obstacole privind exclusiv imaginea live din cockpit, testarea butonului `Flash` (far LED) și a `Flip 180°`. |
| **01:50 – 02:00** | **7. Quiz Kahoot & Încheiere** | Evaluare teoretică de 12 întrebări din `quiz.md` (GitHub, FPV, BLE vs Wi-Fi, SoftAP și ESP32-CAM) și deconectarea acumulatorilor. |

---

## 4. Ghid Detaliat Pas cu Pas (Teacher's Master Guide)

### Pasul 1: Prezentarea Interactivă — GitHub, `tak`, FPV și ESP32-CAM (20 min)
Profesorul proiectează cele **4 slide-uri** din `presentation_interactive.md` (sau `index.html`). Elevii citesc pe rând propozițiile numerotate cu voce tare, iar profesorul le fixează tehnic:

1. **GitHub în Ingineria Reală**: Explicăm diferența dintre a trimite fișiere prin chat/USB (unde versiunile se pierd și se amestecă) și a folosi un **repository GitHub**, care păstrează istoricul complet al modificărilor (*version control*) și permite echipelor din toată lumea să colaboreze pe același proiect.
2. **Hub-ul Nostru Oficial (`tak / robot-factory-evolution`)**: De la Lecția 15 înainte, toate programele Arduino, fișierele CAD (`.STEP`), fișierele de design și prezentările vor fi urcate organizat pe lecții în repository-ul **`tak`**. Elevii vor descărca întotdeauna codul oficial de acolo.
3. **Arhitectura FPV Dual-Radio (BLE + Wi-Fi)**:
   - **FPV (*First-Person View*)** înseamnă să conduci robotul privind direct prin camera lui video, ca și cum ai sta în cabina lui.
   - **De ce 2 plăci și 2 protocoale radio?** **BLE** (*Bluetooth Low Energy*) are latență foarte mică și consum redus — perfect pentru tastele `WASD`, dar prea lent pentru video. **Wi-Fi** are lățime de bandă mare — perfect pentru fluxul video MJPEG al camerei ESP32-CAM.
   - **Cum funcționează 16 roboți în aceeași sală fără router?** Fiecare ESP32-CAM pornește propriul hotspot (**SoftAP**) `FPV_01` .. `FPV_16` cu IP fix `192.168.4.1`, împărțit automat pe 4 canale non-suprapuse (1, 5, 9, 13), la putere TX redusă (`8.5 dBm`) și rezoluție `QVGA (320x240)` cu maxim 1 client per cameră.

---

### Pasul 2: Descărcarea Kitului din Repository-ul GitHub `tak` (15 min)
1. Elevii deschid browserul Chrome și intră pe **`https://github.com/the-keybord/tak`**.
2. Navighează în directorul **`robot-factory-evolution`** și identifică structura fișierelor (cod Arduino, controller web, fișiere CAD).
3. Descarcă pachetul (butonul verde **`Code` -> `Download ZIP`** sau folderul dedicat lecției) și îl dezarhivează pe Desktop.
4. Verifică existența celor 3 foldere esențiale ale kitului FPV (stocate în repository și în `materials/fpv-kit/`):
   - `FPV_Cam/` (`FPV_Cam.ino` — firmware-ul pentru ESP32-CAM);
   - `RBFesp/` (`RBFesp.ino` + tab-urile `RemoteCore.h`, `ButtonHandler.h`, `p1.h`–`p4.h` — firmware-ul robotului);
   - `fpv-controller/` (`index.html` + `START_FPV.bat` — cockpitul FPV offline).

---

### Pasul 3: Pauză Scurtă & Alocare `ROBOT_ID` (10 min)
Pauză de 10 minute. Profesorul scrie pe tablă lista numerelor unice **`1` – `16`** în dreptul fiecărui elev, astfel încât fiecare cameră să aibă nume Wi-Fi și canal unic.

---

### Pasul 4: Configurarea și Programarea ESP32-CAM (`FPV_Cam.ino`) (25 min)
1. Elevii conectează modulul **AI-Thinker ESP32-CAM** la laptop prin placa `ESP32-CAM-MB` (cu cablu de date USB scurt).
2. Deschid **`FPV_Cam/FPV_Cam.ino`** în Arduino IDE.
3. Modifică **o singură linie** în partea de sus a codului cu numărul propriu de pe tablă:
   - `#define ROBOT_ID 1` (schimbat în `2`, `3`, ..., `16`).
   - Explicăm ce face codul automat: generează SSID-ul `FPV_01`..`FPV_16`, alege canalul `((ROBOT_ID - 1) % 4) * 4 + 1` (canalele `1, 5, 9, 13`), setează puterea `WIFI_POWER_8_5dBm`, întoarce imaginea corect din senzorul OV2640 (`vflip = 1`, `hmirror = 1`) și pornește endpoint-urile `:81/stream` și `/flash`.
4. Verifică setările din meniul **`Tools`** al Arduino IDE:
   - **Board**: `AI Thinker ESP32-CAM`
   - **Partition Scheme**: `Huge APP (3MB No OTA/1MB SPIFFS)`
   - **PSRAM**: `Enabled`
   - **Port**: portul COM al plăcii USB.
5. Apasă **Upload** (`Ctrl + U`). Dacă apare `Connecting.....___.....`, țin apăsat butonul `IO0`, apasă scurt `RST` și eliberează `IO0`.
6. Deschid **Serial Monitor** la `115200 baud`, apasă `RST` și verifică afișarea:
   - `Wi-Fi SSID : FPV_XX`
   - `Channel    : 1 / 5 / 9 / 13`
   - `Stream URL : http://192.168.4.1:81/stream`
7. *(Opțional — dacă vreun robot nu are firmware-ul `RBFesp` actualizat, elevul încarcă rapid și `RBFesp/RBFesp.ino` selectând placa `ESP32 Dev Module`.)*

---

### Pasul 5: Alimentarea pe Robot & Conectarea Dual-Radio (Wi-Fi + BLE) (20 min)
1. **Separarea Plăcii USB & Regula Critică de Alimentare**: După ce firmware-ul `FPV_Cam.ino` este confirmat în Serial Monitor, elevii deconectează cablul USB și **separă cu grijă placa ESP32-CAM de baza neagră `ESP32-CAM-MB`** (trăgând drept, fără a îndoi pinii). Pe robot se montează **doar placa camerei**, alimentată exclusiv cu 2 fire la pinii **`5V` și `GND`** din linia stabilizată de 5V a robotului (niciodată din pinul de `3.3V` al ESP32-ului principal, pentru a preveni *brownout*-ul).
2. Fixarea camerei în partea frontală a șasiului RF 2.0 (cu lentila orientată înainte, fără fire care să blocheze câmpul vizual).
3. **Secvența de conectare simultană la cele 2 dispozitive de pe același laptop**:
   - **Pas A (Wi-Fi -> ESP32-CAM)**: În Windows Wi-Fi, elevul se conectează la rețeaua proprie **`FPV_XX`** (parola `12345678`). Mesajul Windows *„No internet, secured”* este normal.
   - **Pas B (Server Local Offline)**: Elevul dă dublu-click pe **`START_FPV.bat`** din folderul `fpv-controller/`. Se pornește `python -m http.server 8080` și se deschide automat Chrome la **`http://localhost:8080`**. *(Explicăm pe scurt de ce folosim `localhost`: funcționează 100% offline fără internet, permite Web Bluetooth ca *Secure Context* și nu blochează stream-ul HTTP al camerei prin *Mixed Content*!)*
   - **Pas C (Camera + BLE în același tab)**:
     1. Click pe butonul verde **`Connect Camera`** -> apare video live de la `192.168.4.1:81/stream`. Dacă imaginea e inversată față de poziția mecanică a camerei, se apasă **`Flip 180°`**.
     2. Pornirea comutatorului robotului RF 2.0 și click pe butonul albastru **`Connect BLE`** -> selectarea robotului propriu în fereastra Bluetooth a Chrome -> LED-urile `CAM` și `BLE` devin ambele verzi!

---

### Pasul 6: Provocarea Practică — Blind FPV Driving (20 min)
- Elevii își testează pe rând (sau în grupe de câte 4, câte unul de pe fiecare canal Wi-Fi) roboții într-un mini-traseu cu jaloane.
- **Regula Blind FPV**: Pilotul stă cu spatele la arenă (sau cu un paravan de carton în față) și conduce robotul prin `W A S D` privind **exclusiv fluxul video live** de pe ecranul laptopului!
- **Test far LED**: Pentru o zonă umbrită (un „tunel” dintr-o cutie de carton), pilotul apasă butonul **`Flash: ON`** din cockpit pentru a aprinde LED-ul integrat de pe ESP32-CAM și a naviga prin tunel.

---

### Pasul 7: Quiz Kahoot & Debriefing (10 min)
Profesorul rulează quiz-ul Kahoot cu cele **10 întrebări teoretice** din `quiz.md` (importate din `quiz.xlsx`) despre GitHub, version control, FPV, BLE vs Wi-Fi, SoftAP și arhitectura dual-radio. La final, elevii opresc bateriile și pun modulele în cutii.
