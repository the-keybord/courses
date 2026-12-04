# Agent Rules & Guidelines

This file contains instructions and guidelines for AI agents working in this repository.

## Repository Overview
- **Purpose**: Repository containing curricula, lesson plans, and course materials designed for kids' courses across various educational domains.

---

## Core Guidelines for Agents

### 1. Target Audience & Content Design
- All curricula and lesson materials in this repository are designed for **kids' courses** across different domains (e.g., programming, science, creative arts, logic, etc.).
- Content, explanations, and instructions must be clear, engaging, structured, and age-appropriate for children.

### 2. Directory Structure & Mandatory Lesson Bundle
- **Isolated Course Directories**: Each course has its own dedicated directory.
- **Separate Lesson Directories**: Within a course directory, each lesson has its own dedicated folder (e.g., `lesson-00/`, `lesson-01/`, `lesson-02/`).
- **The Mandatory Lesson Bundle**: Every lesson directory across all courses must contain these core files:
  1. `README.md`: Complete teacher's master document (operational timeline, deep narrative theory, step-by-step demo guide, student workflow, and wrap-up; references `quiz.md` for the quiz step).
  2. `presentation_interactive.md`: Interactive reading slide-by-slide blueprint formatted specifically with **3–4 clearly separated, numbered sentences per slide** (typically 4–6 concise slides) designed for students to take turns reading out loud from the board, accompanied by teacher guidance notes and a dedicated **Gemini AI Pro Master Prompt** configured with strict directives to never shorten or omit text. *(Note: `presentation.md` and `presentation_summary.md` are discontinued).*
  3. `quiz.md` & `quiz.xlsx`: Complete interactive Kahoot quiz file containing 10–15 questions, 4 options (strictly 1–3 words each), balanced answer lengths, and pedagogical explanations, accompanied by a ready-to-import Kahoot spreadsheet (`quiz.xlsx`).
  4. `risks.md`: Complete pedagogical & technical pre-mortem risk analysis (potential bottlenecks, boredom/frustration triggers, technical failure points, teacher safeguards, and quick verification checklist).

### 3. Course Master File & Single Source of Truth (SSOT)
- **Course Master Hub**: Each course directory contains **one master file** (`README.md`) serving as the course hub (vision, target age, prerequisites, learning objectives, and lesson overviews).
- **Lesson `README.md` as Definitive Source of Truth**:
  - Within each lesson folder, `README.md` is the primary, authoritative master document for that entire lesson.
  - Any manual edits made by the instructor/maintainer in `README.md` represent **official, authoritative changes**.
  - All derivative files (`presentation_interactive.md` and `quiz.md`) derive strictly from `README.md` and must be updated to maintain total consistency with it.

### 4. Course & Lesson Identification Codes
- **Standardized Identification System**: Every course and individual lesson uses a precise identifier code across all document titles and metadata.
- **3D School Course Family (`3DS`)**:
  - **Level 1 (`3DS1`)**: `3d-school-junior` (Ages 7–9).
  - **Level 2 (`3DS2`)**: `3d-school-start` (Ages 10–12).
  - **Level 3 (`3DS3`)**: `3d-school-pro` (Ages 12–14).
- **Robot Factory Course Family (`RBF`)**:
  - **Level 2 (`RBF2`)**: `robot-factory-evolution` (Ages 11–15).
- **Lesson Code Formula**: `<CourseCode>.<LessonNumber>`
  - Examples for `3d-school-start`: Lesson 00 is `3DS2.0`, Lesson 01 is `3DS2.1`, Lesson 02 is `3DS2.2`, etc.
  - Examples for `3d-school-junior`: Lesson 00 is `3DS1.0`, Lesson 01 is `3DS1.1`, etc.
  - Examples for `3d-school-pro`: Lesson 00 is `3DS3.0`, Lesson 01 is `3DS3.1`, etc.
  - Examples for `robot-factory-evolution`: Lesson 01 is `RBF2.1`, Lesson 02 is `RBF2.2`, Lesson 03 is `RBF2.3`, Lesson 04 is `RBF2.4`, etc.
- **Code Placement**:
  - In the main document title: `# Lecția 00 [3DS2.0]: Titlu Lecție` or `# Lecția 04 [RBF2.4]: Titlu Lecție`
  - In Section 1 Metadata: `- **Cod Lecție**: RBF2.4`
  - In presentation file titles: `# Prezentare: Lecția 04 [RBF2.4] – Titlu Lecție`

### 5. Hardware & Slicing Software Ecosystem (3D School Family)
- **Standard 3D Printers**: Across all 3D School courses (`3d-school-junior`, `3d-school-start`, `3d-school-pro`), classrooms use **Bambu Lab A1** printers, and sometimes **A2L** or **A1 Combo** (with AMS lite).
- **Official Slicing Software**: The slicing software used by instructors for file preparation, slicing, multi-model plate distribution, and print queue management is strictly **Bambu Studio**.
- **CAD Software**: **Tinkercad** (via Tinkercad Classroom) is the primary 3D modeling environment for Junior and Start courses.

### 6. Course-Specific Agent Rules & Module Specifications
- **Hierarchical Inheritance**: Global guidelines are defined here in the root `AGENTS.md`.
- **Course-Level `AGENTS.md`**: Individual course directories contain their own `AGENTS.md` file complementing the global rules with course-specific workflows.
- **Course Modules Specification**:
  - **`3d-school-start`** (`3DS2`): 4 modules — `Laboratorul Creativ`, `Fabrica de jucării`, `Descoperă Orașul`, `Descoperă Natura`.
  - **`3d-school-pro`** (`3DS3`): 4 modules — `3D Design & Engineering`, `Product Design`, `Architect & Urbanism`, `Character Design`.
  - **`3d-school-junior`** (`3DS1`): No modules — each lesson is an independent topic/theme focusing on simple modeling and real-world encyclopedia discoveries.
  - **`robot-factory-evolution`**: Free-relate hands-on format — focused on RF 2.0 hardware rebuild, BLE control transition, sensor integration, team identity, and the Orbit Odyssey challenge.

### 7. Language Guidelines & Direct English Technical Terminology
- **Course Materials**: All student-facing content, lesson plans, presentations, quizzes, worksheets, and teacher scripts are written in natural, modern **Romanian** (calibrated for students in the Republic of Moldova).
- **Agent Communication & Meta**: Agent rules, commit messages, code comments, and chat conversations with the user are conducted in **English**.
- **Direct English Technical Terminology (No Archaic/Forced Romanian Translations)**:
  - In technical domains (robotics, electronics, hardware, 3D printing, programming), **do NOT use forced, archaic, or unnatural Romanian translations** that students in Moldova have never used or heard (e.g., avoid `cupru cositorit`, `fier galvanat`, `fir lițat`, `miez masiv`, `tub termocontractil`, `pasul pinilor`, `polarizare mecanică`).
  - **Use standard English terms directly in the text** (e.g., `tinned copper`, `galvanized steel`, `stranded wire`, `solid core wire`, `heat shrink`, `crimping`, `pitch`, `mechanical keying / keying`, `header pins`, `jumper wires`, `breadboard`, `brownout`, `servo`, `nozzle`, `extruder`, `bed leveling`, `warping`).
  - Keep Romanian sentences conversational, direct, punchy, and clear, integrating standard international engineering and Maker terminology directly in English just as real-world robotics engineers and makers communicate.

### 8. Lesson Content & Writing Style (Clear, Practical & Age-Appropriate)
- **Direct & Clear Pedagogical Style**: All lesson `README.md` files must be written in a clear, well-structured, and easy-to-follow instructional format.
- **No Overly Artistic / Literary Language**: Strictly avoid flowery prose, excessive epithets, theatrical metaphors, and dramatic exaggerations. Explanations should be simple, natural, and accessible for the kids' target age group without artificial literary embellishments.
- **Explicit & Practical Explanations**: Avoid bare, uninformative bullet points, but keep concepts grounded in concrete facts, technical clarity, practical steps, and easy-to-understand real-world examples. Teacher guides and student tasks must be explicit and straightforward.

### 9. Formatting Restrictions: No ASCII Art Diagrams or Pseudo-Tables
- **Strict Prohibition of ASCII Art**: Never generate ASCII art diagrams, ASCII drawings, ASCII circuit schematics, ASCII room layouts, or ASCII pseudo-box tables inside lesson documents.
- **Literal Prose Explanations**: Present all concepts, lesson plans, pedagogical flows, and technical instructions in **literal prose as an essay** and clean descriptive text.

### 10. Mandatory Lesson Document Structure (`README.md` Layout)
Every lesson plan must be structured cleanly and logically without splitting content:
1. **Section 1: General Lesson Information & Essential Questions**:
   - Metadata: **Cod Lecție** (e.g. `3DS2.0`), age group, total duration (120 min), module, practical project, and 3+ essential learning questions.
   - **Resource & Material Links Block**: Reserved strictly for external web links (URLs such as Google Drive slides, Kahoot live game, external documentation); **never** include local workspace files here. Formatted cleanly as:
     ```markdown
     ### 🔗 Resurse & Linkuri Utile
     - **Prezentare**: <URL>
     - **Kahoot**: <URL>
     - **Alte Materiale**: <URL> (optional)
     ```
   - **No Local Filesystem Links in Documents**: Never insert local filesystem URLs (such as `file:///...`) or workspace markdown links inside lesson documents (`README.md`, `presentation.md`, `presentation_summary.md`, `quiz.md`, `risks.md`). Always refer to other workspace/bundle files using plain text or backticks (e.g., `quiz.md`, `risks.md`).
2. **Section 2: Teacher Preparation Checklist (`Pregătirea Lecției (Checklist Profesor)`)**:
   - Placed directly before the timeline table.
   - Actionable checklist specifying everything that must be set up before students enter the room:
     - **Software & Digital Accounts**: e.g., Tinkercad Classroom created, class code active, student nicknames generated/printed for instant login, presentation and Kahoot tabs opened, Bambu Studio ready.
     - **Hardware & 3D Printers**: e.g., Bambu Lab A1 / A2L / A1 Combo powered on, filaments loaded, print bed clean and leveled, Bambu Studio configured.
     - **Physical Classroom Materials**: e.g., icebreaker mystery items, tactile samples, keyrings, calipers, badges, or attendance sheets.
3. **Section 3: Lesson Plan Minute-by-Minute (Timeline Table)**:
   - Placed after preparation as the master operational roadmap for the 120-minute session.
   - Summarizes time blocks, step numbers, and concise stage descriptions.
4. **Section 4: Explicit & Comprehensive Elaboration of Each Step**:
   - Sequential, essay-like narrative detail for each timeline stage:
     - Icebreaker / model collection.
     - Theoretical narrative and presentation delivery.
     - Step-by-step teacher demonstration with exact software parameters and navigation shortcuts.
     - Student practical workflow.
     - Interactive Kahoot quiz (Step 7) — concise operational instructions, platform link, and explicit reference pointing to `quiz.md` (the full question bank, choices, and explanations reside in `quiz.md`).
     - Wrap-up, clean-up, and group activities.

### 11. Interactive Kahoot Quizzes Standards (`quiz.md` & `quiz.xlsx`)
- **Dedicated File (`quiz.md`)**: All quiz questions, answer choices, correct markings, and pedagogical explanations must reside in a separate, dedicated `quiz.md` file within each lesson directory. Quizzes are **never** embedded directly in `README.md` (which links/refers to `quiz.md`) or in presentation files (to prevent spoilers).
- **Mandatory Kahoot Import Spreadsheet (`quiz.xlsx`)**:
  - Whenever a quiz is generated (in `quiz.md` or as part of any lesson materials), an accompanying **`.xlsx` spreadsheet ready to be directly imported into Kahoot** (named `quiz.xlsx`) must always be created alongside it.
  - **Kahoot Spreadsheet Structure & Columns**:
    - Column A: **Question** (character limit: 120 chars).
    - Column B: **Answer 1** (character limit: 75 chars).
    - Column C: **Answer 2** (character limit: 75 chars).
    - Column D: **Answer 3** (character limit: 75 chars).
    - Column E: **Answer 4** (character limit: 75 chars).
    - Column F: **Time limit (sec)** (standard: `20` or `30` seconds).
    - Column G: **Correct answer(s)** (number of the correct option: `1`, `2`, `3`, or `4`; or comma-separated if multiple: `1, 2`).
- **Document Title & Code**: Starts with `# Quiz Kahoot: Lecția XX [<Cod>] – Titlu Lecție`, followed by concise metadata (Cod Lecție, Număr întrebări, Platformă recomandată: Kahoot).
- **Strictly 100% Theoretical Focus (Zero Project Questions)**: Questions directly test and reinforce **EXCLUSIVELY** the theoretical concepts, history, technology, and science taught in the presentation. **Never include questions about the practical modeling project, specific CAD buttons, or project geometries in the quiz.**
- **Question Volume**: Typically **10 to 15 questions** per lesson.
- **Strict 4-Option Structure**: Every question features exactly **4 choices** (`A)`, `B)`, `C)`, `D)`).
- **Answer Correctness (Single vs Multi-Select)**: By default, 1 correct answer. Occasionally and rarely, 2 correct answers (both marked as `*(Corect)*`) to test attentiveness.
- **Style & Tone of Distractors**: Witty, engaging, and plausible. Combine realistic technical distractors with humorous options that keep kids amused.
- **Ultra-Short Answer Choices (Maximum 1–3 Words)**: For fast-paced, real-time Kahoot gameplay on mobile/laptop screens, **each answer option must be very short and punchy (strictly 1 to 3 words maximum)**. Never write long sentences or paragraphs inside the answer choices.
- **Length Balancing (Anti-Longest Answer Bias)**: **Never make the correct answer the longest choice!** Keep options balanced in length.
- **Pedagogical Explanations**: The context, explanation, and reinforcement belong strictly in the explanation block (`> **Explicație**: ...`), displayed by the teacher after the question ends.

### 12. Interactive Presentation Specification (`presentation_interactive.md`)
- **Sole Official Presentation Document**: To eliminate duplicate maintenance overhead and keep presentations dynamic, `presentation_interactive.md` is the **only presentation format** maintained in the lesson bundle (`presentation.md` and `presentation_summary.md` are discontinued).
- **Concise Scope**: Typically **4 to 5 concise slides** (maximum 6), focusing strictly on core concepts without overwhelming kids.
- **Interactive Reading Structure**: Formatted specifically with **3–4 clearly separated, numbered sentences per slide** designed for students to take turns reading out loud from the screen/board, accompanied by actionable teacher guidance notes.
- **100% Pure Theoretical Focus**: Presentations focus **exclusively on theoretical knowledge, history, physics, mechanics, and concepts**. Never include practical CAD project steps, modeling instructions, or checklists in presentations (those belong solely in `README.md`).
- **Gemini AI Pro Master Prompt Block**: Begins with a copy-paste ready prompt calibrated specifically for **Gemini AI Pro**, with explicit, strict directives:
  - **Zero Shortening Directive**: Instructs the AI **never to shorten, summarize, merge, or omit** any information, facts, or sentences from the provided text.
  - **Strict Structure**: Organizes information exactly as specified in the prompt slide by slide, preserving the exact numbered sentences and teacher guidance notes.
  - **Visual Directives (Mandatory Light Theme)**: 16:9 widescreen format, **strictly Light Theme** (clean white or very soft off-white/light-gray slide background, light modern cards with subtle borders/shadows, dark high-contrast text for maximum readability on classroom projectors and screens, and crisp vibrant accent colors — **never** use dark-mode or dark-navy slide backgrounds), clean typography, and age-appropriate mature design.

### 14. Critical Review Filter & Anti-Boredom Quality Standard
- **Mandatory Critical Filter**: Everything created or updated in this repository (curricula, lesson plans, challenges, demos, and presentations) must be rigorously analyzed through a critical, pre-mortem lens to identify what might fail, cause friction, or fall flat in a real classroom setting.
- **Combatting Boredom & Monotony**:
  - **No Passive Monologues**: Keep theoretical delivery dynamic, narrative-driven, interactive, and grounded in exciting real-world applications, pop tech, or gaming engineering rather than dry textbook lectures.
  - **High Student Agency**: Ensure hands-on segments empower kids to make genuine creative and technical decisions rather than passively following rigid, button-by-button recipes.
- **Calibrated Maturity (Avoid Overly Childish Tone)**:
  - Treat students with respect as real makers, inventors, designers, and engineers.
  - Strictly avoid cringe, condescending, or babyish tropes (especially for older kids and teens who disengage instantly if content feels patronizing).
  - Strike the golden ratio: friendly and accessible, but authentic, cool, and technically stimulating.
- **Proactive Classroom Risk Analysis & Risks Files (`risks.md`)**:
  - When analyzing lessons or when requested, a dedicated risk analysis file (`risks.md`) can be created to evaluate potential classroom failure points, pacing bottlenecks, frustration risks, and boredom triggers, accompanied by actionable safeguards and teacher quick checklists.
  - **Review-Only Policy (Zero Automatic Tweaks)**: The risk file (`risks.md`) is strictly for human instructor/author review and analysis. Agents must **NEVER** automatically apply suggestions or tweak the core lesson bundle files (`README.md`, `presentation.md`, `presentation_summary.md`, `quiz.md`) based on the risks file. The course author will analyze the risks and implement any changes solely at their own discretion.

### 15. Plain Markdown Formatting: Prohibition of LaTeX Math Delimiters (`$`) & Clean Escaping
- **Strict Prohibition of LaTeX Math Delimiters (`$ ... $` or `$$ ... $$`) for Dimensions and Text**:
  - Never use LaTeX math delimiters (`$`) for standard dimensions, measurements, tolerances, angles, or course variables (e.g., strictly avoid `$60 \times 60\text{ mm}$`, `$10\text{ – }15\text{ mm}$`, `$1.5\text{ – }2\text{ mm}$`, `$15^\circ$`, `$N$`, `$N-1$`).
  - In Markdown renderers (GitHub, VS Code, web viewers), unrendered LaTeX delimiters produce messy raw output (such as `\text{...}`, unparsed backslashes, or broken italics).
  - Always write measurements, dimensions, angles, and lesson indexes as **clean, plain literal text**: e.g., `60 x 60 mm`, `10 – 15 mm`, `1.5 – 2 mm`, `15°`, `Lecția N`, `Lecția N - 1`.
- **Proper Escaping of Literal Dollar Symbols (`\$`)**:
  - When a literal dollar sign is used in text (such as currency values `$50`, variable names, or syntax examples outside code blocks), it must be properly escaped with a backslash (`\$`) or enclosed inside backtick code spans (e.g. `` `$price` ``) to prevent markdown engines from erroneously entering math mode across paragraphs.

---

### 16. Strict Scope Discipline: No Unrequested Technical Details
- **Match the Instructor's Exact Brief & Depth**: Strictly adhere to the topics, narrative flow, and level of technical detail explicitly requested by the instructor.
- **Zero Unrequested Technical Bloat**: If the instructor specifies a narrative, conceptual, or high-level vibe without asking for deep technical details, engine internals, extra syntax, or sub-topics, **do NOT invent or inject them**. Add technical depth only when explicitly requested.

---

## Additional Rules
*(Future rules will be appended here as specified by the repository maintainer.)*

