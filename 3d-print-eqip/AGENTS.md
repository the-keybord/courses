# 3D Print EQIP Course - Agent Rules & Guidelines

This file complements the global repository [`AGENTS.md`](../AGENTS.md) with specific rules and standards for the **3D Print EQIP** teacher training course.

---

## 1. Course Architecture & Context

- **Course Name**: 3D Print EQIP (*Integrarea modelării și imprimării 3D în procesul de predare*)
- **Program Context**: Proiectul „Îmbunătățirea Calității Educației” (EQIP), Ministerul Educației și Cercetării al Republicii Moldova / ATIC (Aria 3 — Modelare 3D, imprimare 3D și fabricație digitală).
- **Course Code**: **EQIP3D**
- **Module Code Format**: **`EQIP3D.<N>`** (e.g., Module 01 is **`EQIP3D.1`**, Module 02 is **`EQIP3D.2`**, etc.)
- **Target Audience**: **7 teachers (*cadre didactice*)** from non-technical backgrounds across various school subjects, working in pairs (1 printer per pair).
- **Total Duration & Format**: **1 full training day (`09:00 – 17:00`)**, face-to-face (*față în față*), structured into **3 active sessions** (`09:10–10:30`, `11:00–13:30`, `14:30–17:00`) plus 2 breaks (`10:30–11:00` coffee, `13:30–14:30` lunch) during which all 4 printers run automatically.
- **Core Tools & Hardware**:
  - **4 3D Printers (Prusa or Bambu Lab)**: 1 printer allocated per pair of participants for hands-on practice (inspecting axes, loading `filament`, changing a `nozzle`, and live printing). Instructions must remain compatible with both **Prusa** (`PrusaSlicer`) and **Bambu Lab** (`Bambu Studio`).
  - **Free-First Software Ecosystem (with Paid Mentions & Approx. Prices)**: Rely primarily on **free tools** (`Printables`, `PrusaSlicer` / `Bambu Studio`, `Tinkercad`, `Meshy AI` free tier), while briefly mentioning **paid tools/plans and their approximate prices** so teachers know what options exist beyond free tiers.

---

## 2. Language & Terminology Policy

- **Natural Romanian (Republic of Moldova)**:
  - All course materials, module guides, handouts, and teacher-facing content must be written in natural, clear, modern **Romanian calibrated for the Republic of Moldova** (collegial, adult-educator register).
- **Romanian Technical Terms by Default**:
  - Unlike the kids' courses in this repository, **prefer clear Romanian technical terms** whenever they are natural and easy for non-technical teachers to understand (e.g., *imprimare 3D*, *model digital*, *piesă imprimată*, *plan de lucru*, *platformă de imprimare*, *straturi*, *redimensionare*, *aliniere*, *grupare*, *previzualizare*, *fișier de imprimare*, *consumabile*).
- **Controlled English Terms List (Instructor-Managed)**:
  - Specific 3D printing and software terms explicitly approved by the instructor must remain in **English** so teachers recognize them directly inside the software interfaces and on the printer.
  - **Approved English Terms**: `Tinkercad`, `slicer`, `extruder`, `stepper`, `nozzle`, `filament`, `STL`, `CAD`, `Printables`, `MakerWorld`, `Thingiverse`, `Cults3D`, `Meshy AI`, `Prusa`, `Bambu Lab`, `FLL`, `FTC`, `3D`, `export`, `import`.
  - *(Additional English terms specified by the instructor — e.g., software menus, printer parts, or slicing parameters — will be appended here as the course is developed.)*

---

## 3. Easy Entry-Level & Non-Technical Pedagogical Design

- **Zero Prior Technical Experience Assumed**:
  - This course is **not** intended for engineers or IT specialists. Assume participants are encountering 3D modeling and 3D printing for the very first time.
  - Dedicate generous, patient onboarding right from the beginning: real-world classroom examples, demystifying how a digital model becomes a physical object, simple safety rules, basic mouse/camera navigation, and step-by-step guided demonstrations before any independent practice.
- **Respectful Adult-Educator Tone**:
  - Write as trainer-to-teacher (collegial, clear, encouraging, practical).
  - Avoid childish language (unlike kids' courses) AND avoid dense engineering jargon or intimidating technical specifications.
- **Strict Scope Discipline (No Unrequested Technical Details)**:
  - Strictly follow the instructor's brief and narrative flow. Do **not** inject unrequested advanced CAD features, deep slicer settings, firmware mechanics, or hardware troubleshooting unless explicitly asked.

---

## 4. Markdown-Only File Structure

- **All Course Materials in `.md` Files**:
  - Everything in this course is structured cleanly in Markdown (`.md`) files.
  - Do **not** generate kids' course derivative files (`presentation_interactive.md`, `quiz.md`, `quiz.xlsx`, `risks.md`) unless explicitly requested by the instructor.
- **Directory Layout (One-Day Unified Format)**:
  - `README.md`: Single unified master document & full trainer script covering the entire day (`09:00 – 17:00`, all 3 sessions + 2 printing breaks).
  - `AGENTS.md`: Course-specific agent rules and English terms whitelist.
- **Formatting Rules**:
  - Strictly **no ASCII art diagrams** or box drawings (use clean Markdown tables and clear prose).
  - Strictly **no LaTeX `$` math delimiters** for dimensions or measurements (write plain text like `60 x 40 mm`, `2 mm`).
  - Strictly **no local `file:///` links** inside course documents.
