# Analiza Pre-Mortem a Riscurilor Pedagogice & Tehnice: Lecția 15 [RBF2.15]

Acest document reprezintă analiza preventivă a riscurilor hardware, RF (Wi-Fi/BLE) și software pentru instructorul cursului **Robot Factory: Evolution** (11–15 ani) în cadrul Lecției 15 (*Workflow GitHub `tak`, Arhitectura FPV & Control Dual-Radio BLE + Wi-Fi*). Documentul este destinat exclusiv analizei și pregătirii profesorului.

---

## 1. Riscuri Tehnice & Puncte Critice RF / Hardware

### Risc 1: Coliziuni Wi-Fi la 16 Camere ESP32-CAM Simultane (`ROBOT_ID` Duplicat)
- **Descriere**: Dacă mai mulți elevi uită să schimbe `#define ROBOT_ID 1` din `FPV_Cam.ino`, toate camerele vor emite același SSID (`FPV_01`) pe Canalul 1, provocând conectări încrucișate între laptopuri și lag masiv pe 2.4 GHz.
- **Soluție / Safeguard Pedagogic**:
  - Scrieți clar pe tablă numărul unic (`1`–`16`) alocat fiecărui elev înainte de pasul de compilare.
  - Verificați rapid în Serial Monitor la fiecare banc afișarea corectă a `Wi-Fi SSID : FPV_XX` și a canalului (`1`, `5`, `9` sau `13`).
  - Pentru proba finală *Blind FPV Driving*, rulați câte **4 roboți simultan** (unul de pe fiecare canal: 1, 5, 9, 13) pentru latență video impecabilă.

### Risc 2: Brownout pe ESP32-CAM la Pornirea Motoarelor TT
- **Descriere**: La accelerarea bruscă a celor 2 motoare DC ale robotului RF 2.0, tensiunea bateriei 2S poate scădea brusc pentru câteva milisecunde. Dacă ESP32-CAM este alimentat din același regulator slab (sau, mai grav, din pinul `3.3V` al ESP32-ului principal), camera se va reseta instantaneu și va pierde stream-ul video.
- **Soluție / Safeguard Pedagogic**:
  - Interziceți categoric alimentarea ESP32-CAM din pinul `3.3V`; folosiți exclusiv intrarea **`5V`** dintr-un regulator dedicat (cu condensator electrolitic `470 µF` pe `5V`/`GND`) sau un mini-powerbank 5V separat pe durata primelor teste FPV.

### Risc 3: Web Bluetooth Blocat prin Deschiderea Directă a `index.html` (`file://`)
- **Descriere**: Dacă elevul dă dublu-click direct pe `index.html` în loc de `START_FPV.bat`, Chrome deschide pagina ca `file:///...` și blochează complet `navigator.bluetooth` (butonul `Connect BLE` nu va funcționa).
- **Soluție / Safeguard Pedagogic**:
  - `fpv-controller/index.html` afișează automat un banner galben de avertizare dacă detectează `file://`.
  - Insistați pe regula simplă: **întotdeauna pornim cockpitul din `START_FPV.bat`** (`http://localhost:8080`). Verificați din timp că `python` este instalat în PATH pe laptopurile laboratorului.

### Risc 4: Eroare de Upload pe ESP32-CAM („Failed to connect to ESP32”)
- **Descriere**: Plăcile AI-Thinker ESP32-CAM au frecvent nevoie de intrare manuală în bootloader la upload, iar cablurile USB „doar de încărcare” (fără fire de date D+/D-) nu afișează niciun port COM.
- **Soluție / Safeguard Pedagogic**:
  - Testați și etichetați dinainte cablurile micro-USB de date.
  - Demonstrați secvența de bootloader pe `ESP32-CAM-MB`: țineți apăsat `IO0` -> apăsați scurt `RST` -> eliberați `IO0` exact când apare `Connecting...`.

### Risc 5: Pierderea Internetului Când Laptopul se Conectează la `FPV_XX`
- **Descriere**: În clipa în care elevul conectează Windows Wi-Fi la hotspot-ul `FPV_XX`, laptopul nu mai are internet. Dacă nu a descărcat deja kitul din GitHub `tak`, nu îl va mai putea descărca până nu revine pe rețeaua cu internet.
- **Soluție / Safeguard Pedagogic**:
  - Respectați strict ordinea din timeline: **1) Descărcarea din GitHub `tak` (cu internet)** -> **2) Dezarhivarea pe Desktop** -> **3) Abia apoi conectarea Wi-Fi la `FPV_XX` și pornirea `START_FPV.bat` (100% offline)**.

---

## 2. Riscuri Pedagogice & Dinamica Clasei

### Risc 6: Blocaj la Prima Utilizare a GitHub
- **Descriere**: Elevii care nu au mai folosit GitHub pot da click direct pe fișierul `.ino` și pot copia greșit codul din browser (cu numere de linie sau HTML) în loc să descarce arhiva ZIP completă.
- **Soluție / Safeguard Pedagogic**:
  - Demonstrați la proiector descărcarea curată prin butonul verde **`Code` -> `Download ZIP`** și extragerea folderului cu `Extract All` înainte de a deschide orice fișier în Arduino IDE.

---

## 3. Lista Rapidă de Verificare pentru Profesor (Quick Verification Checklist)

- [ ] Repository-ul `https://github.com/the-keybord/tak` (`robot-factory-evolution/`) este public și conține kitul FPV actualizat.
- [ ] Lista cu `ROBOT_ID` unic (`1`–`16`) este afișată pe tablă.
- [ ] Python 3 și Google Chrome/Edge sunt funcționale pe toate laptopurile (`START_FPV.bat` testat pe cel puțin un laptop).
- [ ] Placa `AI Thinker ESP32-CAM` + setările `Huge APP` și `PSRAM: Enabled` sunt verificate în Arduino IDE.
- [ ] Toți roboții RF 2.0 au acumulatorii 2S încărcați (> 7.8V) și o sursă curată de 5.0V pregătită pentru ESP32-CAM.
