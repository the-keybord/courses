# Analiza Riscurilor & Pre-Mortem: Lecția 14 [3DS2.14] – Finalizarea Setului de Șah Magnetic & Marea Recapitulare Kahoot

> **Notă**: Acest document este destinat exclusiv analizei și pregătirii profesorului înainte de lecție.

---

## 1. Riscuri Tehnice & de Printare 3D (Critice)

1. **Scalare greșită sau dimensiune eronată a `GAURA MAgnet`**
   - **Risc**: Elevii redimensionează accidental cilindrul `GAURA MAgnet` (`31.5 x 11 mm`) sau îl ridică peste `Z = 0` înainte de grupare -> lăcașul fie nu mai străpunge baza, fie devine prea îngust pentru magnetul `6 x 2 mm` la printarea de 20%.
   - **Măsură preventivă**: Insistați ca elevii să folosească întotdeauna `Ctrl + D` (duplicare) pe `GAURA MAgnet`, să apese tasta `D` (lipire pe `Workplane`) și să verifice vizual **pe sub `Workplane`** că fiecare piesă are gaura circulară curată dedesubt.

2. **Crucea Regelui sau colții coroanei Reginei prea subțiri la 20%**
   - **Risc**: La scara 5× din Tinkercad, o cruce de `5 mm` pare solidă pe ecran, dar la 20% ajunge la doar `1 mm` și se rupe imediat la desprinderea de pe patul imprimantei.
   - **Măsură preventivă**: Impuneți regula pragului minim de **`10 mm`** în Tinkercad (`2 mm` la printare) pentru brațele crucii Regelui și verificați ca cilindrii `Hole` din coroana Reginei să nu taie prea adânc în gâtul coroanei.

3. **Capul Calului plutind sau necentrat pe bază**
   - **Risc**: Deoarece Calul combină o bază `Revolve` (`70 mm`) cu o siluetă extrudată 2D, elevii pot lăsa un mic spațiu de aer (`1–2 mm`) între cap și bază, făcând piesa să se desprindă în 2 bucăți la printare.
   - **Măsură preventivă**: Cereți elevilor să coboare capul Calului cu `3–5 mm` *în interiorul* bazei `Revolve` înainte de `Ctrl + G` și să folosească `Align` (`L`) pe centrul X/Y.

---

## 2. Riscuri Pedagogice & de Ritm (Pacing)

1. **Încărcare mare în Pasul 6 (3 piese + 6 găuri de magnet)**
   - **Risc**: Dacă elevii pierd prea mult timp căutând o imagine de Rege sau poziționând manual steaua de cilindri la Regină, riscă să nu mai aibă timp pentru `GAURA MAgnet` sau pentru Mega Kahoot-ul de 28 de întrebări.
   - **Măsură preventivă**: Păstrați prezentarea scurtă (2 slide-uri = max. 13 min) și oferiți grupul de cilindri `Hole` pentru coroana Reginei gata asamblat în șablon (`duFcpjethpw-3ds-214`), astfel încât elevii să se concentreze pe aliniere și pe provocarea Regelui.

2. **Oboseală spre finalul Mega Kahoot-ului (28 întrebări)**
   - **Risc**: 28 de întrebări cu pauze lungi de explicații pot depăși 25–30 de minute și pot scădea ritmul spre final.
   - **Măsură preventivă**: Setați strict **`20 secunde`** per întrebare și treceți rapid peste întrebările la care >80% din clasă a răspuns corect; opriți-vă 10 secunde doar la întrebările unde au apărut confuzii.

---

## 3. Checklist Rapid de Verificare (Profesor, minutul 90)
- [ ] Toate cele 6 tipuri de piese au **`GAURA MAgnet`** (`31.5 x 11 mm`) vizibilă de sub `Workplane` (`Z = 0`).
- [ ] **Regele** este vizibil mai înalt decât **Regina**, iar crucea are grosime minimă `10 mm` în Tinkercad.
- [ ] Etichetele de ghidaj (`loc pentru rege`, `GAURA MAgnet`) și imaginile de referință au fost șterse înainte de salvare.
- [ ] Proiectul este salvat cu numele `3DS2.14_SahComplet_NumeElev`.
