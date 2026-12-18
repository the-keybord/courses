# Analiza Pre-Mortem a Riscurilor Pedagogice & Tehnice: Lecția 13 [3DS2.13]

Acest document reprezintă analiza preventivă a riscurilor tehnice, de modelare `Revolve` și de scalare 3D pentru instructorul cursului **3D School Start** (10–12 ani) în cadrul Lecției 13 (*Istoria Șahului, Unealta `Revolve` & Pion, Turn, Nebun*). Documentul este destinat exclusiv analizei și pregătirii profesorului.

---

## 1. Riscuri Tehnice & Puncte Critice de Modelare 3D (`Revolve`)

### Risc 1: Elevii Desenează ÎNTREAGA Siluetă a Piesei în Loc de Doar JUMĂTATE (`Half-Profile`)
- **Descriere**: Este cea mai frecventă greșeală la prima utilizare a uneltei `Revolve`: elevul trasează conturul complet (atât partea stângă, cât și partea dreaptă) al Pionului peste imaginea de referință. Când se aplică revoluția de 360°, forma se auto-intersectează sau devine de două ori mai lată și deformată.
- **Soluție / Safeguard Pedagogic**:
  - Demonstrați vizual pe tablă regula „Oglinzii”: tăiem mental piesa exact pe mijloc cu o linie verticală dreaptă și desenăm **doar jumătatea dreaptă**, lipită de axa centrală!

### Risc 2: Profilul `Revolve` Nu Este Lipit de Axa Centrală (Gaură Ascunsă prin Mijlocul Piesei)
- **Descriere**: Dacă linia verticală interioară a schiței nu stă exact pe axa de rotație (rămâne chiar și un gol de `2–3 mm`), piesa rezultată va avea un tunel gol pe mijloc (ca o gogoașă verticală) și se va rupe ușor după scalarea la 20%–25%.
- **Soluție / Safeguard Pedagogic**:
  - Verificați la fiecare stație de sus (*Top View*) că vârful Pionului și baza sunt complet pline, fără niciun orificiu central.

### Risc 3: Crenelurile Turnului și Vârful Nebunului Devin Prea Subțiri la Scalarea de 20%–25%
- **Descriere**: La scara de lucru (`60 / 70 / 80 mm`), un perete de `4 mm` pare solid pe ecran. Dar când scalăm modelul la **`20%`** în Bambu Studio, `4 mm × 0.20 = 0.8 mm` (doar 2 linii de duză de `0.4 mm`!), ceea ce face crenelurile Turnului sau gâtul Pionului extrem de fragile!
- **Soluție / Safeguard Pedagogic**:
  - Impuneți o regulă simplă de grosime la scara mare: **nimic nu are voie să fie mai subțire de `10 mm` în Tinkercad** (`10 mm × 20% = 2.0 mm` real; `10 mm × 25% = 2.5 mm` real — super rezistent la printare!).
  - În Bambu Studio, activați **`Wall generator: Arachne`** și preferați scalarea la **`25%`** (`15 / 17.5 / 20 mm`) pentru piese de șah rezistente și ușor de prins de către copii!

### Risc 4: Crestătura Oblică a Nebunului (`Box` Hole la 45°) Taie Complet Capul Piesei
- **Descriere**: La a 3-a piesă (Nebunul), dacă elevul împinge cutia `Hole` prea adânc în capul Nebunului, partea de sus se desprinde complet ca o insulă plutitoare în aer.
- **Soluție / Safeguard Pedagogic**:
  - Regula jumătății: crestătura oblică intră cel mult până la axa centrală a capului, lăsând mereu jumătatea opusă complet solidă.

### Risc 5: Exportarea Pozei de Referință sau a Cilindrului Portocaliu Separat de Piesă
- **Descriere**: Dacă elevul uită să șteargă imaginile verticale de referință sau lasă piesa plutind deasupra cilindrului portocaliu, STL-ul final va avea geometrie inutilă sau piese care nu ating `Z = 0`.
- **Soluție / Safeguard Pedagogic**:
  - Înainte de finalul orei, fiecare elev șterge (sau ascunde/mută departe) imaginile de referință, grupează baza cilindrică cu corpul piesei (dacă sunt separate) și apasă **`D`** (*Drop to Workplane*) pe fiecare dintre cele 3 piese.

---

## 2. Riscuri Pedagogice & Dinamica Clasei

### Risc 6: Elevii Pierd Prea Mult Timp Căutând Imaginea Nebunului pe Google
- **Descriere**: La provocarea independentă (Piesa 3 — Nebunul), unii copii pot petrece 15 minute căutând imagini 3D în perspectivă (care nu merg pentru `Revolve`) în loc de o siluetă simplă din profil.
- **Soluție / Safeguard Pedagogic**:
  - Scrieți exact pe tablă termenul de căutare: **`chess bishop silhouette png`** și impuneți un cronometru de **2 minute** pentru alegerea imaginii. Păstrați 2 imagini de rezervă salvate într-un folder comun pentru cine nu găsește rapid.

### Risc 7: Distragerea cu Zarurile & Pionii Primiți din Lecția 12
- **Descriere**: Elevii vor dori să arunce zarurile echilibrate pe bancă în timpul prezentării despre șah.
- **Soluție / Safeguard Pedagogic**:
  - Aplicați ferm „Parcarea Jucăriilor” după primele 3 minute de test din Pasul 1.

---

## 3. Lista Rapidă de Verificare pentru Profesor (Quick Verification Checklist)

- [ ] Zarurile echilibrate și cei 4 pioni colorați din Lecția 12 sunt printați și sortați pe elevi.
- [ ] Șablonul Tinkercad **`Copy and Tinker`** (baza `60 mm` + poză Pion, baza `70 mm` + poză Turn) este public și testat dintr-un cont de elev.
- [ ] Un set fizic de șah (Pion, Turn, Nebun) este pe catedră pentru demonstrația simetriei de rotație.
- [ ] Mostre printate 3D la `20%` și `25%` sunt pe catedră pentru decizia scării finale.
- [ ] În Bambu Studio, `Wall generator: Arachne` este activat și grosimea crenelurilor Turnului este verificată în **Preview**.
