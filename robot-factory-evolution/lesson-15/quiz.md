# Quiz Kahoot: Lecția 15 [RBF2.15] – GitHub, Hub-ul `tak` & Sistemul FPV Dual-Radio

- **Cod Lecție**: RBF2.15
- **Număr Întrebări**: 12
- **Platformă Recomandată**: Kahoot!
- **Format Răspunsuri**: 4 variante per întrebare, ultra-scurte (1–3 cuvinte), lungimi echilibrate.
- **Focalizare**: 100% Teorie (GitHub, version control, repository, hub-ul `tak`, FPV, BLE vs Wi-Fi, SoftAP și arhitectura dual-radio).

---

### Întrebarea 1
Cum se numește un proiect salvat pe platforma GitHub?
- A) Un folder USB
- B) Un repository *(Corect)*
- C) Un cablu serial
- D) Un driver video
> **Explicație**: Pe GitHub, fiecare proiect care conține cod sursă, fișiere 3D și documentație se numește repository (pe scurt, „repo”).

---

### Întrebarea 2
Ce îți permite să faci controlul versiunilor (version control) pe GitHub?
- A) Să revii la cod *(Corect)*
- B) Să încarci bateria
- C) Să crești Wi-Fi
- D) Să printezi 3D
> **Explicație**: Controlul versiunilor păstrează istoricul tuturor modificărilor, permițându-ți să revii oricând la o versiune funcțională dacă apare un bug.

---

### Întrebarea 3
Ce tipuri de fișiere pot fi stocate într-un repository GitHub precum „tak”?
- A) Doar poze JPG
- B) Doar muzică MP3
- C) Cod și STEP *(Corect)*
- D) Doar parole PDF
> **Explicație**: GitHub stochează nu doar cod sursă (Arduino, Python, HTML), ci și modele 3D STEP, fișiere de design, documentație și prezentări.

---

### Întrebarea 4
Cum se numește conceptul de a avea un singur loc oficial pentru toate fișierele unui proiect?
- A) Single Source *(Corect)*
- B) Double Backup
- C) Random Folder
- D) Local Cache
> **Explicație**: Echipele profesionale folosesc un „Single Source of Truth” (o singură sursă oficială de adevăr) precum repository-ul nostru `tak`, pentru ca toată lumea să descarce aceeași versiune corectă.

---

### Întrebarea 5
Ce înseamnă acronimul FPV în robotică și drone?
- A) Fast Power Volt
- B) First-Person View *(Corect)*
- C) Full Pixel Video
- D) Free Port Value
> **Explicație**: FPV (First-Person View) înseamnă să pilotezi robotul privind live prin camera lui video, ca și cum ai sta în cabina de comandă.

---

### Întrebarea 6
De ce este ideal protocolul BLE (Bluetooth Low Energy) pentru comenzile WASD ale robotului?
- A) Latență foarte mică *(Corect)*
- B) Transmite video 4K
- C) Încarcă motoarele
- D) Are ecran inclus
> **Explicație**: BLE oferă latență foarte mică și consum redus, fiind excelent pentru comenzi scurte și rapide de tip WASD, dar are lățime de bandă prea mică pentru video.

---

### Întrebarea 7
De ce folosim Wi-Fi în locul BLE pentru camera video ESP32-CAM?
- A) Lățime bandă mare *(Corect)*
- B) Nu consumă curent
- C) Nu are antenă
- D) Merge sub apă
> **Explicație**: Fluxul video live (MJPEG) trimite zeci de kilobiți pe secundă, ceea ce necesită lățimea de bandă mare a protocolului Wi-Fi.

---

### Întrebarea 8
Cum funcționează camera ESP32-CAM în clasă fără un router Wi-Fi comun?
- A) Prin cablu HDMI
- B) Prin hotspot SoftAP *(Corect)*
- C) Prin infraroșu IR
- D) Prin card SD
> **Explicație**: În modul SoftAP (Software Access Point), fiecare ESP32-CAM creează propria rețea Wi-Fi (ex. `FPV_01`) la care se conectează direct laptopul elevului.

---

### Întrebarea 9
Comunică direct placa ESP32 a robotului cu placa ESP32-CAM în sistemul nostru FPV?
- A) Da, prin Bluetooth
- B) Da, prin fibră
- C) Nu, sunt independente *(Corect)*
- D) Da, prin buzzer
> **Explicație**: Cele două plăci sunt independente pe același șasiu: robotul vorbește prin BLE cu laptopul, iar camera vorbește prin Wi-Fi cu laptopul.

---

### Întrebarea 10
Ce dispozitiv reunește simultan conexiunea Wi-Fi a camerei și conexiunea BLE a robotului?
- A) Acumulatorul 18650
- B) Laptopul pilotului *(Corect)*
- C) Driverul TB6612FNG
- D) Senzorul de linie
> **Explicație**: Laptopul (având atât modul Wi-Fi, cât și modul Bluetooth) se conectează simultan la ambele dispozitive și le afișează împreună în cockpitul din browser.

---

### Întrebarea 11
De ce are modulul ESP32-CAM portul USB pe o placă separată (ESP32-CAM-MB)?
- A) Ca să fie compact *(Corect)*
- B) Nu încape antena
- C) Pentru sunet stereo
- D) Nu suportă USB
> **Explicație**: Placa USB separată (ESP32-CAM-MB) se folosește doar la programare, păstrând placa camerei ultra-compactă, ușoară și cu consum minim odată montată pe robot.

---

### Întrebarea 12
La ce 2 pini se alimentează placa ESP32-CAM după ce separăm baza USB și o montăm pe robot?
- A) TX și RX
- B) 5V și GND *(Corect)*
- C) 3.3V și IO0
- D) SDA și SCL
> **Explicație**: Odată separată de placa USB, camera ESP32-CAM se alimentează exclusiv la pinii `5V` și `GND` din linia stabilizată de 5V, fără fire de date către ESP32-ul principal.
