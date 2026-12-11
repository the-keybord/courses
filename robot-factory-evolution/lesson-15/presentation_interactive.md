# Prezentare Interactivă: Lecția 15 [RBF2.15] – GitHub, Hub-ul `tak` & Sistemul FPV Dual-Radio

> ### 🤖 Gemini AI Pro Master Prompt (Directivă pentru Generarea Prezentării)
> Copiază și inserează promptul de mai jos direct în **Gemini AI Pro** pentru a genera prezentarea vizuală a lecției:
>
> ```text
> Creează o prezentare educațională interactivă de înaltă calitate în format 16:9 widescreen, în stil Google Material Design 3 (Light Theme), destinată elevilor de robotică (11–15 ani), calibrată pe baza următorului text structurat.
> 
> DIRECTIVE STRICTE DE STRUCTURĂ ȘI CONȚINUT:
> 1. PĂSTREAZĂ INTEGRAL TEXTUL: Este STRICT INTERZISĂ scurtarea, sintetizarea, omiterea sau reformularea oricărei propoziții din conținutul furnizat. Fiecare slide trebuie să conțină exact cele 4 propoziții numerotate specificate mai jos.
> 2. DESIGN MATERIAL 3 (LIGHT THEME OBLIGATORIE): Fundal alb-gri deschis curat (#F7F9FC), carduri albe elevate (#FFFFFF) fără chenare grele, imagini și scheme tehnice borderless, contrast puternic (#1A1C1E) și accente tonale moderne de albastru, verde și violet. Este STRICT INTERZIS fundalul întunecat.
> 3. FĂRĂ ELEMENTE COPILĂREȘTI: Stil tehnic, matur și curat, de laborator de inginerie și software.
> 
> Conținutul exact al slide-urilor este următorul:
> ```

---

## Slide 1: Ce Este GitHub și De Ce Îl Folosesc Programatorii Profesioniști?

1. GitHub este cea mai mare platformă cloud din lume unde programatorii și inginerii își salvează codul sursă, schemele și fișierele tehnice în proiecte numite repository-uri.
2. Principalul său super-power este controlul versiunilor (version control): fiecare modificare este salvată în istoric, astfel încât poți reveni oricând la o versiune funcțională dacă apare un bug.
3. Companii precum Google, NASA, SpaceX și milioane de dezvoltatori open-source folosesc GitHub ca să colaboreze pe același proiect fără să își trimită fișiere pe stick-uri USB sau pe chat.
4. Pe GitHub nu se păstrează doar cod C++ sau Python, ci și documentație, modele 3D (fișiere STEP) și resurse complete gata de descărcat oricând.

> **Ghidul Profesorului**:
> Întrebați clasa cine a pierdut vreodată un fișier care „ieri mergea, dar azi l-am stricat”. Explicați că GitHub funcționează ca un sistem de „save points” din jocuri video, dar pentru cod și proiecte de inginerie.

---

## Slide 2: Noul Nostru Hub GitHub (`tak / robot-factory-evolution`)

1. Începând cu lecția de astăzi, toate resursele cursului nostru sunt centralizate în repository-ul oficial GitHub numit „tak”, în directorul robot-factory-evolution.
2. Acolo vei găsi organizat pe lecții fiecare program Arduino, interfețele web de control, fișierele 3D STEP, materialele de design și prezentările cursului.
3. În loc să copiem cod fragmentat de pe tablă sau să ne bazăm pe stick-uri USB, vei descărca direct versiunea curată și verificată a fiecărui proiect din GitHub.
4. Aceasta este exact metoda de lucru din echipele reale de robotică: un singur loc oficial (Single Source of Truth) de unde toată lumea ia cele mai noi fișiere.

> **Ghidul Profesorului**:
> Proiectați pe ecran pagina `github.com/the-keybord/tak` -> `robot-factory-evolution` și arătați clar unde se află butonul verde `Code -> Download ZIP` pentru descărcarea rapidă a proiectelor.

---

## Slide 3: Sistemul FPV – Cum Combinăm BLE și Wi-Fi pe Robot?

1. FPV (First-Person View) înseamnă să pilotezi robotul privind live prin camera lui video, ca și cum ai sta direct în cabina de comandă.
2. Pentru că Bluetooth Low Energy (BLE) este ultra-rapid la comenzi WASD dar prea lent pentru video, iar Wi-Fi are lățime de bandă mare pentru video live, combinăm ambele protocoale radio în paralel.
3. Robotul RF 2.0 folosește două plăci independente: placa ESP32 principală primește comenzile WASD prin BLE, iar modulul ESP32-CAM creează propriul hotspot Wi-Fi (SoftAP) și transmite fluxul video live.
4. Laptopul tău se conectează simultan la ambele dispozitive — prin Wi-Fi la camera ESP32-CAM și prin Bluetooth la robot — reunind imaginea video și tastele WASD într-un singur cockpit offline.

> **Ghidul Profesorului**:
> Subliniați ideea cheie: cele două plăci ESP32 nu comunică între ele, ci doar stau pe același șasiu; laptopul (care are atât placă Wi-Fi, cât și modul Bluetooth) este puntea care se conectează simultan la amândouă!

---

## Slide 4: Modulul ESP32-CAM – Origine, Placa USB Separată & Montajul pe Robot

1. Modulul ESP32-CAM a fost creat în 2019 de compania AI-Thinker pe baza cipului Espressif ESP32, combinând procesor dual-core, Wi-Fi, slot microSD și cameră OV2640 de 2 MP într-o placă minusculă și accesibilă.
2. Portul USB nu este integrat direct pe cameră, ci pe o placă detașabilă numită ESP32-CAM-MB, astfel încât modulul camerei să rămână ultra-compact, ușor și cu consum minim de energie în roboți și dispozitive IoT.
3. Folosim placa USB doar la programare în Arduino IDE; imediat ce codul este încărcat în memoria Flash, separăm cele două plăci și montăm pe robot doar camera, fără baza USB.
4. Pe robotul RF 2.0, camera separată are nevoie de doar două fire de alimentare — pinii 5V și GND legați la linia stabilizată de 5V a robotului — fără niciun fir de date către ESP32-ul principal.

> **Ghidul Profesorului**:
> Demonstrați fizic în fața clasei cum se desprinde placa ESP32-CAM de pe baza neagră ESP32-CAM-MB (trăgând drept, fără a îndoi pinii!) și arătați clar pe spatele plăcii inscripțiile pinilor `5V` și `GND` din colț.

---

## Slide 5: De Ce e Viața de Inginer Atât de Complicată? (Setup-ul Nostru „Nebun”)

1. Te întrebi de ce nu există un singur buton magic care face totul? În ingineria reală fiecare piesă are un compromis: Bluetooth-ul nu poate duce video, iar Chrome blochează Bluetooth-ul pe un IP local până nu îi dai tu permisiunea explicită!
2. De aceea avem acest „boss-level setup”: separăm camera de baza USB, activăm permisiunea în Chrome și limităm viteza motoarelor ca să nu „fure” curentul camerei și să o reseteze (brownout).
3. Chiar și pe Marte, roverele NASA folosesc computere și sisteme radio separate pentru roți și pentru camere, tocmai ca să nu pice tot robotul dacă un singur sistem are o problemă.
4. Așa că dacă azi setup-ul pare puțin nebun și plin de pași — felicitări, tocmai ai intrat oficial în lumea inginerilor adevărați care fac sisteme complexe să lucreze împreună!

> **Ghidul Profesorului**:
> Râdeți puțin împreună cu clasa despre cât de „over-engineered” pare un robot FPV la început, apoi subliniați mândria momentului în care ambele LED-uri (`CAM` și `BLE`) se fac verzi în același timp!

---

## Slide 6: Checklist-ul de Supraviețuire Înainte de Start (Pre-Flight Check!)

1. Identitate unică în cod: nu uita să schimbi numele robotului (`BLUETOOTH_NAME`) în programul robotului și numărul Wi-Fi (`ROBOT_ID` → `FPV_XX`) în programul camerei, altfel vei pilota robotul colegului!
2. Montaj & Polaritate (`+` / `-`): separă baza USB, montează ESP32-CAM pe robot și fixeaz-o drept cu bandă adezivă ca să nu filmeze tavanul — și verifică de 2 ori să NU inversezi firele `+` (5V) și `-` (GND) de la placa principală!
3. Permisiunea Chrome (o singură dată): pe PC și Android Chrome, folosește cele 2 butoane Copy din banner pentru `chrome://flags/#unsafely-treat-insecure-origin-as-secure` cu `http://192.168.4.1`, apasă Enabled și Relaunch (pe iPhone folosește direct Bluefy).
4. Testul Direcțiilor: apasă W înainte de cursă! Dacă robotul o ia invers sau strâmb din cauza firelor motoarelor, rezolvă instant din telecomandă cu butoanele `⇄ Swap L/R`, `⇅ Inv L` și `⇅ Inv R`!

> **Ghidul Profesorului**:
> Parcurgeți cele 4 puncte pe tablă ca un adevărat „Pre-Flight Checklist” de lansare de rachetă: niciun robot nu intră în arena FPV până nu bifează toate cele 4 verificări!
