# Prezentare Interactivă: Lecția 15 [RBF2.15] – GitHub, Hub-ul `tak` & Sistemul FPV Dual-Radio

> ### 🤖 Gemini AI Pro Master Prompt (Directivă pentru Generarea Prezentării)
> Copiază și inserează promptul de mai jos direct în **Gemini AI Pro** pentru a genera prezentarea vizuală a lecției:
>
> ```text
> Creează o prezentare educațională interactivă de înaltă calitate în format 16:9 widescreen, în stil Google Material Design 3 (Light Theme), destinată elevilor de robotică (11–15 ani), calibrată pe baza următorului text structurat.
> 
> DIRECTIVE STRICTE DE STRUCTURĂ ȘI CONȚINUT:
> 1. PĂSTREAZĂ INTEGRAL TEXTUL: Este STRICT INTERZISĂ scurtarea, sintetizarea, omiterea sau reformularea oricărei propoziții din conținutul furnizat.
> 2. DESIGN MATERIAL 3 (LIGHT THEME OBLIGATORIE): Fundal alb-gri deschis curat (#F7F9FC), carduri albe elevate (#FFFFFF), contrast puternic (#1A1C1E) și accente tonale moderne. Este STRICT INTERZIS fundalul întunecat.
> 
> Conținutul exact al slide-urilor este următorul:
> ```

---

## Slide 1: Ce Este GitHub și De Ce Îl Folosesc Programatorii Profesioniști?

1. GitHub este platforma cloud unde inginerii își salvează proiectele în repository-uri.
2. Controlul versiunilor salvează istoricul, ca să revii oricând la o versiune bună.
3. Google, NASA și SpaceX îl folosesc în locul stick-urilor USB și al chat-urilor.
4. Stochează cod, modele 3D STEP, scheme și prezentări gata de descărcat.

> **Ghidul Profesorului**:
> Improvizați pe ideea de „save points” din jocuri video aplicate la cod și proiecte de robotică.

---

## Slide 2: Noul Nostru Hub GitHub (`tak / robot-factory-evolution`)

1. Toate resursele noastre sunt acum în repo-ul oficial „tak” / robot-factory-evolution.
2. Găsești pe lecții codul Arduino, fișierele STEP, design-ul și prezentările.
3. Descarci direct versiunea curată prin Code → Download ZIP, fără stick-uri USB.
4. Un singur loc oficial (Single Source of Truth) pentru toată echipa.

> **Ghidul Profesorului**:
> Arătați live `github.com/the-keybord/tak` -> `robot-factory-evolution` și butonul verde `Code -> Download ZIP`.

---

## Slide 3: Sistemul FPV – Cum Combinăm BLE și Wi-Fi pe Robot?

1. FPV (First-Person View) înseamnă să conduci robotul privind live prin camera lui.
2. BLE este ultra-rapid pentru tastele WASD, dar prea lent pentru video.
3. ESP32-CAM creează propriul Wi-Fi (SoftAP) și transmite video + cockpitul web.
4. Telefonul sau laptopul leagă simultan Wi-Fi (video) + Bluetooth (control).

> **Ghidul Profesorului**:
> Subliniați că cele 2 plăci nu comunică între ele — telefonul/laptopul le reunește în `http://192.168.4.1`.

---

## Slide 4: Modulul ESP32-CAM – Placa USB Separată & Montajul pe Robot

1. ESP32-CAM (AI-Thinker, 2019) pune Wi-Fi, procesor și cameră 2 MP pe o placă minusculă.
2. Portul USB stă pe placa separată ESP32-CAM-MB ca să rămână camera ușoară și compactă.
3. După upload în Arduino IDE, separăm baza USB și punem pe robot doar camera.
4. Camera primește doar 2 fire: 5V și GND de la placa robotului (niciodată 3.3V!).

> **Ghidul Profesorului**:
> Demonstrați fizic separarea plăcii ESP32-CAM de baza neagră USB și arătați pinii `5V` și `GND`.

---

## Slide 5: De Ce e Viața de Inginer Atât de Complicată?

1. Nu există „1 buton magic”: Bluetooth nu duce video, iar Chrome cere permisiune.
2. Limităm viteza motoarelor (145/255) ca să nu dea brownout la cameră.
3. Chiar și roverele NASA folosesc sisteme separate pentru roți și camere.
4. Pare complicat? Felicitări — exact așa arată ingineria reală!

> **Ghidul Profesorului**:
> Faceți haz de setup-ul „boss-level” și sărbătoriți momentul când `CAM` și `BLE` devin ambele verzi!

---

## Slide 6: Checklist-ul de Supraviețuire Înainte de Start

1. Schimbă numele robotului (`BLUETOOTH_NAME`) și numărul Wi-Fi (`ROBOT_ID`) în cod!
2. Scoate baza USB, lipește camera drept cu bandă adezivă și verifică `+` / `-` (`5V` / `GND`)!
3. Activează o dată permisiunea în Chrome (`chrome://flags` → `192.168.4.1`; iPhone = Bluefy).
4. Testează `W A S D + Q / E` și reglează direcția cu `⇄ Swap L/R`, `⇅ Inv L`, `⇅ Inv R`!

> **Ghidul Profesorului**:
> Bifați cele 4 puncte împreună cu clasa ca un adevărat Pre-Flight Check înainte de pornirea în arenă.
