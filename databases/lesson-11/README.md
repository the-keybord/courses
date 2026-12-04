# Lecția 11 [DB1.11]: Practică Intensivă Multi-Table JOINs (`Person-Card-Bank` & Proiectul `Factory`)

---

## 1. Informații Generale & Obiective Certiport

- **Cod Lecție**: DB1.11
- **Modul**: Interogări Multi-Tabel, Relații 1:N & M:N, Agregare pe JOIN-uri în T-SQL
- **Vârsta Țintă**: 15 – 18 ani (Liceu / Pregătire Examen Certiport ITS Databases & BAC)
- **Durată Totală**: 120 minute (2 ore)
- **Mediu de Lucru Practic**: [OneCompiler - SQL Server (T-SQL)](https://onecompiler.com/sqlserver)
- **Aliniere Certiport ITS Databases**:
  - **Domain 3: Data Retrieval (DQL)** — Combinarea a 2 și 3 tabele folosind `INNER JOIN` și `LEFT JOIN`, identificarea înregistrărilor neasociate (`IS NULL`), agregare (`COUNT`, `AVG`, `GROUP BY`) și sortare (`ORDER BY`, `TOP 1`) pe rezultate de tip `JOIN`.
  - **Domain 1: Database Design** — Lucrul practic cu un tabel de legătură (*junction table*, ex: `Assignment`) pentru relații Many-to-Many (`M:N`).
- **Format Didactic**: Sesiune 100% practică în OneCompiler, împărțită în două etape mari: (1) construcția bazei `Person` / `Card` / `Bank`, testarea `JOIN`-urilor 1 câte 1 și apoi unirea tuturor celor 3 tabele; (2) construcția bazei `Factory` (`Machine`, `Assignment`, `Operator`) și rezolvarea progresivă a celor 17 exerciții de la nivel de bază la nivel avansat.

### Întrebări Esențiale:
1. Cum unim pas cu pas 2 tabele (`Person` + `Card`, `Card` + `Bank`) și apoi toate cele 3 tabele într-o singură interogare `SELECT`?
2. Cum ne ajută `LEFT JOIN` combinat cu `WHERE ... IS NULL` să descoperim rapid entitățile fără pereche (persoane fără card, bănci fără carduri, utilaje sau operatori nerepartizați)?
3. De ce este necesar tabelul intermediar `Assignment` între `Machine` și `Operator` și cum scriem un `JOIN` prin el?
4. Cum combinăm `LEFT JOIN` / `INNER JOIN` cu `COUNT()`, `GROUP BY`, `ORDER BY` și `TOP 1` pentru rapoarte reale?

### Resurse & Linkuri Utile
- **Compilator Online T-SQL (OneCompiler)**: https://onecompiler.com/sqlserver
- **Documentație Microsoft T-SQL (JOIN)**: https://learn.microsoft.com/en-us/sql/t-sql/queries/from-transact-sql
- **Kahoot**: https://kahoot.com/

---

## 2. Pregătirea Lecției (Checklist Profesor)

- [ ] Mediul OneCompiler (SQL Server / T-SQL) deschis și pregătit pentru proiecție live.
- [ ] Tabelele din Partea 1 (`Person`, `Card`, `Bank`) și Partea 2 (`Machine`, `Operator`, `Assignment`) pregătite pentru prezentare la tablă.
- [ ] Fișierul `student.md` pregătit pentru distribuire la finalul lecției.
- [ ] Fișierul `quiz.xlsx` importat în Kahoot pentru verificarea finală.

---

## 3. Planul de Desfășurare (Timeline 120 min)

| Interval | Etapă | Activitate Principală |
| :---: | :--- | :--- |
| **00:00 – 00:15** | **1. Crearea & Popularea Tabelelor `Person`, `Bank`, `Card`** | Construirea celor 3 tabele în OneCompiler și observarea cazurilor speciale (`Razvan` fără card, `OTP` fără carduri, cardul `307 Visa` cu `Owner_id = NULL`). |
| **00:15 – 00:40** | **2. JOIN 1 câte 1 & JOIN pe Toate 3 Tabelele** | Unirea `Person` + `Card`, apoi `Card` + `Bank` (`INNER JOIN` vs `LEFT JOIN`), urmată de unirea tuturor celor 3 tabele într-o singură interogare. |
| **00:40 – 00:55** | **3. Construcția Bazei de Date `Factory`** | Crearea și popularea tabelelor `Machine`, `Operator` și `Assignment` (10 utilaje, 10 operatori, 15 repartizări). |
| **00:55 – 01:45** | **4. Atelier Progresiv: 17 Exerciții (`Factory`)** | Rezolvarea exercițiilor de la foarte ușor la foarte greu: Nivel 1 (`1`–`3`), Nivel 2 (`2.1`–`2.7` – JOIN-uri și `IS NULL`), Nivel 3 (`3.1`–`3.7` – agregări, `GROUP BY`, `TOP 1`). |
| **01:45 – 02:00** | **5. Mini-Quiz Certiport ITS & Concluzii** | Rularea testului de 8 întrebări din Secțiunea 5 (`quiz.xlsx`) și analiza capcanelor de examen. |

---

## 4. Ghid Didactic Pas cu Pas (Teacher's Master Guide)

### Pasul 1: Crearea & Popularea Tabelelor `Person`, `Bank` și `Card` (15 min)

Elevii creează și populează cele 3 tabele în OneCompiler. Atrageți atenția asupra celor 3 cazuri intenționate din date:
- `Razvan` (`person_id = 101`) nu are niciun card.
- `OTP` (`bank_id = 204`) nu are niciun card emis.
- Cardul `307` (`Visa`) are `Owner_id = NULL` (nu aparține niciunei persoane).

```sql
CREATE TABLE Person (
    person_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE Bank (
    bank_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE Card (
    card_id INT PRIMARY KEY,
    number INT NOT NULL,
    name VARCHAR(50) NOT NULL,
    Owner_id INT NULL FOREIGN KEY REFERENCES Person(person_id),
    Bank_id INT NOT NULL FOREIGN KEY REFERENCES Bank(bank_id)
);

INSERT INTO Person (person_id, name) VALUES
(101, 'Razvan'),
(102, 'Marius'),
(103, 'Betty'),
(104, 'Ilinca');

INSERT INTO Bank (bank_id, name) VALUES
(201, 'maib'),
(202, 'micb'),
(203, 'Victoriabank'),
(204, 'OTP');

INSERT INTO Card (card_id, number, name, Owner_id, Bank_id) VALUES
(301, 5345, 'Gama', 102, 201),
(302, 6754, 'Junior', 103, 203),
(303, 7876, 'Gold', 102, 201),
(304, 3534, 'Platinum', 104, 203),
(305, 8678, 'Salarial', 104, 202),
(306, 2343, 'Premium', 103, 201),
(307, 3243, 'Visa', NULL, 201);
```

---

### Pasul 2: JOIN 1 câte 1 & Unirea Tuturor Celor 3 Tabele (25 min)

Se exersează mai întâi legarea a câte 2 tabele, observând diferența dintre `INNER JOIN` și `LEFT JOIN`, apoi se leagă toate 3 împreună.

#### A. JOIN 1 câte 1: `Person` + `Card`
```sql
-- 1. INNER JOIN: doar persoanele care au card (Razvan si cardul 307 dispar)
SELECT p.name AS PersonName, c.name AS CardName, c.number
FROM Person p
INNER JOIN Card c ON p.person_id = c.Owner_id;

-- 2. LEFT JOIN: toate persoanele (Razvan apare cu NULL la card)
SELECT p.name AS PersonName, c.name AS CardName, c.number
FROM Person p
LEFT JOIN Card c ON p.person_id = c.Owner_id;
```

#### B. JOIN 1 câte 1: `Card` + `Bank`
```sql
-- 1. INNER JOIN: toate cardurile cu banca lor (OTP dispare)
SELECT c.name AS CardName, c.number, b.name AS BankName
FROM Card c
INNER JOIN Bank b ON c.Bank_id = b.bank_id;

-- 2. LEFT JOIN dinspre Bank: toate bancile (OTP apare cu NULL la card)
SELECT b.name AS BankName, c.name AS CardName, c.number
FROM Bank b
LEFT JOIN Card c ON b.bank_id = c.Bank_id;
```

#### C. Unirea Tuturor Celor 3 Tabele (`Person` + `Card` + `Bank`)
Observați că `Card` este tabelul din mijloc care conține ambele chei străine (`Owner_id` și `Bank_id`):

```sql
-- 1. INNER JOIN pe toate 3 tabelele (doar cardurile cu proprietar si banca - 6 randuri)
SELECT
    p.name AS PersonName,
    c.name AS CardName,
    c.number AS CardNumber,
    b.name AS BankName
FROM Person p
INNER JOIN Card c ON p.person_id = c.Owner_id
INNER JOIN Bank b ON c.Bank_id = b.bank_id;

-- 2. LEFT JOIN pe toate 3 tabelele pornind din Person (Razvan apare cu NULL)
SELECT
    p.name AS PersonName,
    c.name AS CardName,
    c.number AS CardNumber,
    b.name AS BankName
FROM Person p
LEFT JOIN Card c ON p.person_id = c.Owner_id
LEFT JOIN Bank b ON c.Bank_id = b.bank_id;

-- 3. LEFT JOIN pornind din Card (cardul 307 Visa apare cu PersonName = NULL si BankName = maib)
SELECT
    c.name AS CardName,
    c.number AS CardNumber,
    p.name AS PersonName,
    b.name AS BankName
FROM Card c
LEFT JOIN Person p ON c.Owner_id = p.person_id
INNER JOIN Bank b ON c.Bank_id = b.bank_id;
```

---

### Pasul 3: Construcția Bazei de Date `Factory` (15 min)

Elevii deschid un script curat în OneCompiler și construiesc baza de date `Factory` cu 3 tabele: `Machine` (10 utilaje), `Operator` (10 operatori) și tabelul de legătură `Assignment` (15 repartizări).

```sql
CREATE TABLE Machine (
    ID INT PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    Model VARCHAR(20) NOT NULL
);

CREATE TABLE Operator (
    ID INT PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    Experience INT NOT NULL
);

CREATE TABLE Assignment (
    ID INT PRIMARY KEY,
    MachineID INT NOT NULL FOREIGN KEY REFERENCES Machine(ID),
    OperatorID INT NOT NULL FOREIGN KEY REFERENCES Operator(ID)
);

INSERT INTO Machine (ID, Name, Model) VALUES
(1, 'Packing Machine', 'PK10'),
(2, 'Painting Machine', 'PM02'),
(3, 'Wrapping Machine', 'WR03'),
(4, 'Stamping Press', 'SP05'),
(5, 'Drill Press', 'DP01'),
(6, 'Laser Cutter', 'LC99'),
(7, 'CNC Mill', 'CNC01'),
(8, 'Robotic Arm', 'RA07'),
(9, 'Conveyor Belt', 'CB03'),
(10, '3D Printer', '3DP02');

INSERT INTO Operator (ID, Name, Experience) VALUES
(1, 'Andrei P', 1),
(2, 'Ioana S', 1),
(3, 'Nadia V', 2),
(4, 'Tudor C', 3),
(5, 'Sorina J', 2),
(6, 'Alexandru M', 5),
(7, 'Mihai B', 4),
(8, 'Elena F', 1),
(9, 'Leon G', 3),
(10, 'Eva T', 2);

INSERT INTO Assignment (ID, MachineID, OperatorID) VALUES
(1, 1, 1),
(2, 2, 2),
(3, 3, 3),
(4, 4, 4),
(5, 5, 5),
(6, 4, 3),
(7, 7, 7),
(8, 8, 7),
(9, 9, 8),
(10, 1, 8),
(11, 4, 7),
(12, 5, 3),
(13, 7, 4),
(14, 2, 5),
(15, 8, 1);
```

---

### Pasul 4: Atelier Progresiv — 17 Exerciții pe `Factory` (50 min)

Elevii rezolvă exercițiile în ordine crescătoare de dificultate, verificând rezultatul fiecărei interogări în OneCompiler.

#### Nivel 1: Încălzire (`SELECT` & `WHERE`)

1. **Find the operator whose name is `'Nadia V'`.**
```sql
SELECT * FROM Operator
WHERE Name = 'Nadia V';
```

2. **List all operators who have 2 or more years of experience.**
```sql
SELECT * FROM Operator
WHERE Experience >= 2;
```

3. **Find the machine with the model `'PK10'`.**
```sql
SELECT * FROM Machine
WHERE Model = 'PK10';
```

---

#### Nivel 2: Multi-Table `JOIN` & Elemente Neasociate (`IS NULL`)

**2.1 Show a list of all assignments, but instead of IDs, show the Machine Name and the Operator Name.**
```sql
SELECT m.Name AS MachineName, o.Name AS OperatorName
FROM Assignment a
INNER JOIN Machine m ON a.MachineID = m.ID
INNER JOIN Operator o ON a.OperatorID = o.ID;
```

**2.2 What machine (by name) is `'Andrei P'` assigned to?**
*(Rezultat: `Packing Machine`, `Robotic Arm`)*
```sql
SELECT m.Name AS MachineName
FROM Assignment a
INNER JOIN Machine m ON a.MachineID = m.ID
INNER JOIN Operator o ON a.OperatorID = o.ID
WHERE o.Name = 'Andrei P';
```

**2.3 Which operators (by name) are assigned to the `'Stamping Press'`?**
*(Rezultat: `Tudor C`, `Nadia V`, `Mihai B`)*
```sql
SELECT o.Name AS OperatorName
FROM Assignment a
INNER JOIN Machine m ON a.MachineID = m.ID
INNER JOIN Operator o ON a.OperatorID = o.ID
WHERE m.Name = 'Stamping Press';
```

**2.4 List all machines and the name of any operator assigned to them. If a machine is unassigned, it should still appear in the list.**
```sql
SELECT m.Name AS MachineName, o.Name AS OperatorName
FROM Machine m
LEFT JOIN Assignment a ON m.ID = a.MachineID
LEFT JOIN Operator o ON a.OperatorID = o.ID;
```

**2.5 List all operators and the name of any machine they are assigned to. If an operator is unassigned, they should still appear in the list.**
```sql
SELECT o.Name AS OperatorName, m.Name AS MachineName
FROM Operator o
LEFT JOIN Assignment a ON o.ID = a.OperatorID
LEFT JOIN Machine m ON a.MachineID = m.ID;
```

**2.6 List the names of any machines that are not currently assigned to any operator.**
*(Rezultat: `Laser Cutter`, `3D Printer`)*
```sql
SELECT m.Name AS MachineName
FROM Machine m
LEFT JOIN Assignment a ON m.ID = a.MachineID
WHERE a.ID IS NULL;
```

**2.7 List the names of any operators who are not currently assigned to any machine.**
*(Rezultat: `Alexandru M`, `Leon G`, `Eva T`)*
```sql
SELECT o.Name AS OperatorName
FROM Operator o
LEFT JOIN Assignment a ON o.ID = a.OperatorID
WHERE a.ID IS NULL;
```

---

#### Nivel 3: Agregări, Sortare, `JOIN + GROUP BY` & `TOP 1`

**3.1 How many operators are there in total?**
*(Rezultat: `10`)*
```sql
SELECT COUNT(*) AS TotalOperators
FROM Operator;
```

**3.2 What is the average number of years of experience for all operators?**
*(Notă: pe coloană `INT`, `AVG(Experience)` returnează `2`; cu `CAST` la zecimal returnează `2.40`)*
```sql
SELECT AVG(CAST(Experience AS DECIMAL(10, 2))) AS AvgExperience
FROM Operator;
```

**3.3 List the operators' names in alphabetical order.**
```sql
SELECT Name
FROM Operator
ORDER BY Name ASC;
```

**3.4 List the operators' names and experience, from most experienced to least experienced.**
```sql
SELECT Name, Experience
FROM Operator
ORDER BY Experience DESC;
```

**3.5 How many operators are assigned to each machine? List the machine name and the count of operators (`JOIN`, `GROUP BY`).**
*(Cu `LEFT JOIN` și `COUNT(a.OperatorID)` apar inclusiv utilajele cu `0` operatori: `Laser Cutter` și `3D Printer`)*
```sql
SELECT m.Name AS MachineName, COUNT(a.OperatorID) AS OperatorCount
FROM Machine m
LEFT JOIN Assignment a ON m.ID = a.MachineID
GROUP BY m.Name;
```

**3.6 How many machines is each operator assigned to? List the operator name and the count of machines (`JOIN`, `GROUP BY`).**
*(Cu `LEFT JOIN` și `COUNT(a.MachineID)` apar inclusiv operatorii cu `0` utilaje)*
```sql
SELECT o.Name AS OperatorName, COUNT(a.MachineID) AS MachineCount
FROM Operator o
LEFT JOIN Assignment a ON o.ID = a.OperatorID
GROUP BY o.Name;
```

**3.7 Which machine has the most operators?**
*(Rezultat: `Stamping Press` cu `3` operatori)*
```sql
SELECT TOP 1 m.Name AS MachineName, COUNT(a.OperatorID) AS OperatorCount
FROM Machine m
INNER JOIN Assignment a ON m.ID = a.MachineID
GROUP BY m.Name
ORDER BY OperatorCount DESC;
```

---

### Pasul 5: Mini-Quiz Certiport ITS & Concluzii (15 min)

---

## 5. Mini-Quiz Certiport ITS (8 Întrebări de Certificare)

### Întrebarea 1
Care tabel face legătura dintre `Person` și `Bank` în interogarea pe toate 3 tabelele?
- A) `Person`
- B) `Card` *(Corect)*
- C) `Bank`
- D) `Owner`
> **Explicație**: Tabelul `Card` conține ambele chei străine (`Owner_id` spre `Person` și `Bank_id` spre `Bank`), fiind puntea dintre celelalte două tabele.

---

### Întrebarea 2
Ce tip de `JOIN` păstrează persoana `Razvan` în rezultat chiar dacă nu are niciun card?
- A) `LEFT JOIN` *(Corect)*
- B) `INNER JOIN`
- C) `CROSS JOIN`
- D) `SELF JOIN`
> **Explicație**: Pornind din tabelul `Person`, `LEFT JOIN Card` păstrează toate rândurile din stânga și completează cu `NULL` coloanele cardului pentru `Razvan`.

---

### Întrebarea 3
Ce rol are tabelul `Assignment` între `Machine` și `Operator` în baza `Factory`?
- A) Stochează modelele utilajelor
- B) Sortează anii experiență
- C) Leagă relația M:N *(Corect)*
- D) Elimină cheia primară
> **Explicație**: Un utilaj poate avea mai mulți operatori și un operator poate lucra la mai multe utilaje; `Assignment` este tabelul de legătură (*junction table*) al relației `M:N`.

---

### Întrebarea 4
Ce condiție `WHERE` afișează doar utilajele fără niciun operator repartizat?
- A) `MachineID = 0`
- B) `OperatorID = ''`
- C) `a.ID = NULL`
- D) `a.ID IS NULL` *(Corect)*
> **Explicație**: După `Machine m LEFT JOIN Assignment a ON m.ID = a.MachineID`, utilajele fără repartizare au `a.ID IS NULL`.

---

### Întrebarea 5
În `SELECT m.Name, COUNT(a.OperatorID) FROM Machine m LEFT JOIN Assignment a ...`, ce lipsește?
- A) `GROUP BY m.Name` *(Corect)*
- B) `HAVING m.Name`
- C) `ORDER BY a.ID`
- D) `WHERE m.Name`
> **Explicație**: Orice coloană neagregată din `SELECT` (`m.Name`) trebuie inclusă obligatoriu în clauza `GROUP BY`.

---

### Întrebarea 6
De ce folosim `COUNT(a.OperatorID)` în loc de `COUNT(*)` după un `LEFT JOIN`?
- A) Rulează mai rapid
- B) Ignoră rândurile `NULL` *(Corect)*
- C) Elimină duplicatele
- D) Sortează crescător
> **Explicație**: `COUNT(*)` ar număra `1` chiar și pentru utilajele fără operatori (unde `a.OperatorID` este `NULL`); `COUNT(a.OperatorID)` returnează corect `0`.

---

### Întrebarea 7
Ce clauză T-SQL limitează rezultatul la utilajul cu cei mai mulți operatori?
- A) `LIMIT 1`
- B) `FIRST 1`
- C) `TOP 1` *(Corect)*
- D) `MAX 1`
> **Explicație**: În T-SQL (SQL Server), limitarea la primul rând după `ORDER BY ... DESC` se scrie cu `SELECT TOP 1`.

---

### Întrebarea 8
Ce ordine folosim în `ORDER BY` pentru a afișa operatorii de la cea mai mare experiență la cea mai mică?
- A) `ASC`
- B) `TOP`
- C) `HIGH`
- D) `DESC` *(Corect)*
> **Explicație**: `ORDER BY Experience DESC` sortează descrescător, de la cea mai mare valoare spre cea mai mică.
