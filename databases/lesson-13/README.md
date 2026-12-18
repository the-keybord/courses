# Lecția 13 [DB1.13]: Recapitulare Sintaxă DDL & Constrângeri + Test Strict pe Foaie

---

## 1. Informații Generale & Obiective Certiport

- **Cod Lecție**: DB1.13
- **Modul**: Recapitulare Sintaxă DDL (Toate Tipurile de Obiecte), Constrângeri & Evaluare pe Foaie
- **Vârsta Țintă**: 15 – 18 ani (Liceu / Pregătire Examen Certiport ITS Databases & BAC)
- **Durată Totală**: 120 minute (2 ore)
- **Mediu de Lucru Practic**: Foaie și pix (Test fără calculator) + [OneCompiler - SQL Server (T-SQL)](https://onecompiler.com/sqlserver) pentru verificarea ulterioară
- **Aliniere Certiport ITS Databases**:
  - **Domain 1: Database Design** — Aplicarea corectă a constrângerilor (`PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, `CHECK`, `DEFAULT`, `UNIQUE`, `IDENTITY`) în cele 3 forme de scriere (pe coloană, la nivel de tabel, cu `CONSTRAINT` denumit).
  - **Domain 2: Database Object Management using DDL** — Memorarea și scrierea corectă a sintaxei `CREATE`, `ALTER`, `DROP` pentru toate cele 8 tipuri de obiecte (`DATABASE`, `TABLE`, `VIEW`, `FUNCTION`, `PROCEDURE`, `LOGIN`, `USER`, `INDEX`).
  - **Domain 3 & 4: DQL & DML** — Evaluare fără compiler pentru `INSERT`, `UPDATE`, `DELETE`, `SELECT TOP`, `ORDER BY` și relații între tabele (`Student` & `Grades`).
- **Format Didactic**: Prima jumătate a lecției recapitulează sistematic structura DDL pentru fiecare tip de obiect și toate constrângerile. A doua jumătate constă într-un **test strict pe foaie** (fără calculator, fără notițe) pentru a verifica memoria sintaxei și capacitatea de a scrie cod T-SQL curat, urmat de corectare și mini-quiz Kahoot.

### Întrebări Esențiale:
1. Care sunt cele 8 tipuri de obiecte DDL și care este tiparul exact de sintaxă `CREATE` / `ALTER` / `DROP` pentru fiecare?
2. Care sunt cele 5 operații ale comenzii `ALTER TABLE`?
3. Care sunt cele 3 moduri de a scrie constrângerile (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`) în `CREATE TABLE`?
4. Pot scrie corect pe foaie (fără autocompletare și fără compiler) un script complet `CREATE`, `INSERT`, `UPDATE`, `DELETE`, `ALTER`, `VIEW` și `SELECT`?

### Resurse & Linkuri Utile
- **Compilator Online T-SQL (OneCompiler)**: https://onecompiler.com/sqlserver
- **Documentație Microsoft T-SQL (DDL)**: https://learn.microsoft.com/en-us/sql/t-sql/statements/statements
- **Kahoot**: https://kahoot.com/

---

## 2. Pregătirea Lecției (Checklist Profesor)

- [ ] Foaia de sinteză DDL + Constrângeri pregătită pentru proiecție/tablă în prima parte a lecției.
- [ ] Foi albe A4 pentru toți elevii pentru **Testul pe foaie** (telefoanele și calculatoarele închise pe durata testului).
- [ ] Enunțurile celor 10 cerințe ale testului pe foaie pregătite pentru proiectare pe ecran.
- [ ] Fișierul `student.md` (de distribuit doar **după** test) și `quiz.xlsx` importat în Kahoot.

---

## 3. Planul de Desfășurare (Timeline 120 min)

| Interval | Etapă | Activitate Principală |
| :---: | :--- | :--- |
| **00:00 – 00:35** | **1. Recapitulare Structură DDL (Toate cele 8 Obiecte)** | Trecerea în revistă a sintaxei exacte pentru `TABLE`, `VIEW`, `DATABASE`, `FUNCTION`, `PROCEDURE`, `LOGIN`, `USER`, `INDEX`, plus cele 5 comenzi `ALTER TABLE`, `ALTER VIEW` și `DROP`. |
| **00:35 – 00:55** | **2. Recapitulare Constrângeri (`Constraints`)** | Cele 3 forme de scriere (pe coloană, la nivel de tabel, cu `CONSTRAINT [nume]`) pentru `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, plus `NOT NULL`, `DEFAULT`, `UNIQUE`, `IDENTITY`. |
| **00:55 – 01:30** | **3. Test Strict pe Foaie (Fără Calculator)** | Elevii rezolvă individual, pe hârtie, cele 10 sarcini pe tabelele `Student` și `Grades` (fără acces la calculator sau notițe). |
| **01:30 – 01:45** | **4. Corectare Rapidă & Analiza Greșelilor de Sintaxă** | Verificarea soluțiilor corecte la tablă, punctând greșelile frecvente (lipsa `VARCHAR(n)`, omiterea `WHERE` la `UPDATE`/`DELETE`, capcana `ORDER BY birthdate DESC` pentru vârsta crescătoare). |
| **01:45 – 02:00** | **5. Mini-Quiz Kahoot (`quiz.xlsx`)** | Verificare rapidă a sintaxei DDL și a constrângerilor (10 întrebări). |

---

## 4. Ghid Didactic Pas cu Pas (Teacher's Master Guide)

### Pasul 1: Structura DDL pentru Fiecare Tip de Obiect (35 min)

Obiectele DDL principale în T-SQL: **`DATABASE`**, **`TABLE`**, **`PROCEDURE`**, **`VIEW`**, **`FUNCTION`**, **`LOGIN`**, **`USER`**, **`INDEX`**.

#### 1. `CREATE TABLE`
```sql
-- Tipar:
CREATE TABLE [table_name] (
    [col1] [datatype] [constraint],
    [col2] [datatype] [constraint]
);

-- Exemplu:
CREATE TABLE Cars (
    car_id INT PRIMARY KEY,
    name VARCHAR(20) NOT NULL
);
```

#### 2. `CREATE VIEW`
```sql
-- Tipar:
CREATE VIEW [view_name]
AS SELECT [col1], [col2] FROM [table] WHERE [condition];

-- Exemplu:
CREATE VIEW MercedesCars
AS SELECT car_id, name FROM Cars WHERE name LIKE '%Mercedes%';
```

#### 3. `CREATE DATABASE`
```sql
-- Tipar:
CREATE DATABASE [database_name];
USE [database_name];

-- Exemplu:
CREATE DATABASE Dealership;
USE Dealership;
```

#### 4. `CREATE FUNCTION`
```sql
-- Tipar:
CREATE FUNCTION [function_name] (@param1 [datatype], @param2 [datatype])
RETURNS [datatype]
AS BEGIN
    RETURN [value];
END;

-- Exemplu:
CREATE FUNCTION RectanglePerimeter (@length INT, @width INT)
RETURNS INT
AS BEGIN
    RETURN 2 * (@length + @width);
END;
```

#### 5. `CREATE PROCEDURE`
```sql
-- Tipar:
CREATE PROCEDURE [procedure_name]
    @param1 [datatype],
    @param2 [datatype]
AS BEGIN
    -- SQL statements
END;

-- Exemplu si executie:
CREATE PROCEDURE AddNewCar
    @car_id INT,
    @name VARCHAR(20)
AS BEGIN
    INSERT INTO Cars VALUES (@car_id, @name);
END;

EXECUTE AddNewCar 13, 'BMW';
```

#### 6. `CREATE LOGIN` & `CREATE USER`
```sql
-- LOGIN (nivel de server):
CREATE LOGIN [login_name] WITH PASSWORD = '[password]';
CREATE LOGIN Davidan_owner WITH PASSWORD = 'StrongPassword123!';

-- USER (nivel de baza de date, legat de un LOGIN):
CREATE USER [user_name] FOR LOGIN [login_name];
CREATE USER DavidOwner FOR LOGIN Davidan_owner;
```

#### 7. `CREATE INDEX`
```sql
-- Tipar:
CREATE [CLUSTERED | NONCLUSTERED] INDEX [index_name] ON [table_name]([column_name]);

-- Exemple:
CREATE CLUSTERED INDEX IX_Cars_Id ON Cars(car_id);
CREATE NONCLUSTERED INDEX IX_Cars_Model ON Cars(model);
```

#### 8. `ALTER TABLE` (Cele 5 Operații) & `ALTER VIEW`
```sql
-- ALTER TABLE [table_name] + una dintre cele 5 operatii:
ALTER TABLE Cars ADD color VARCHAR(20) NULL;                 -- 1) ADD
ALTER TABLE Cars DROP COLUMN color;                          -- 2) DROP COLUMN
ALTER TABLE Cars ALTER COLUMN name VARCHAR(50);              -- 3) ALTER COLUMN
ALTER TABLE Cars ADD CONSTRAINT UQ_Car_Name UNIQUE (name);   -- 4) ADD CONSTRAINT
ALTER TABLE Cars DROP CONSTRAINT UQ_Car_Name;                -- 5) DROP CONSTRAINT

-- ALTER VIEW:
ALTER VIEW MercedesCars
AS SELECT car_id, name FROM Cars WHERE name LIKE '%Mercedes%';
```

#### 9. `DROP` (Ștergerea Obiectelor)
```sql
DROP TABLE [table_name];
DROP VIEW [view_name];
DROP DATABASE [database_name];
DROP FUNCTION [function_name];
DROP PROCEDURE [procedure_name];
DROP INDEX [index_name] ON [table_name];
```

---

### Pasul 2: Recapitulare Constrângeri (`Constraints`) (20 min)

Pentru constrângerile principale (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`), reamintim cele **3 moduri de scriere** în `CREATE TABLE`: (1) direct pe coloană, (2) la finalul tabelului, (3) cu nume explicit prin `CONSTRAINT [nume]`.

#### 1. `PRIMARY KEY`
```sql
-- 1) Pe coloana:
CREATE TABLE Car (car_id INT PRIMARY KEY);

-- 2) La nivel de tabel (permite si cheie primara compusa):
CREATE TABLE Car (
    car_id INT,
    car_owner_id INT,
    PRIMARY KEY (car_id, car_owner_id)
);

-- 3) Cu nume explicit (CONSTRAINT):
CREATE TABLE Car (
    car_id INT,
    CONSTRAINT PK_Car PRIMARY KEY (car_id)
);
```

#### 2. `FOREIGN KEY`
```sql
-- 1) Pe coloana:
driver_id INT FOREIGN KEY REFERENCES Driver(driver_id)

-- 2) La nivel de tabel:
driver_id INT,
FOREIGN KEY (driver_id) REFERENCES Driver(driver_id)

-- 3) Cu nume explicit (CONSTRAINT):
driver_id INT,
CONSTRAINT FK_Car_Driver FOREIGN KEY (driver_id) REFERENCES Driver(driver_id)
```

#### 3. `CHECK`
```sql
-- 1) Pe coloana:
age INT CHECK (age >= 18)

-- 2) La nivel de tabel (permite conditii pe mai multe coloane):
age INT,
permission VARCHAR(10),
CHECK (age >= 18 OR permission = 'true')

-- 3) Cu nume explicit (CONSTRAINT):
age INT,
CONSTRAINT CHK_Age CHECK (age >= 18)
```

#### 4. `NOT NULL`, `DEFAULT`, `UNIQUE`, `IDENTITY`
```sql
driver_id INT IDENTITY(1,1) PRIMARY KEY,  -- genereaza automat valori pentru cheia primara (echivalent AUTO_INCREMENT)
full_name VARCHAR(50) NOT NULL,           -- nu permite valori NULL
birthday DATE DEFAULT '2001-06-05',       -- valoare implicita daca nu este specificata la INSERT
phone_number VARCHAR(10) UNIQUE           -- interzice valori duplicate
```

---

### Pasul 3: Test Strict pe Foaie (35 min)

**Reguli de desfășurare**: Calculatoarele și telefoanele sunt închise, notițele sunt strânse. Elevii scriu codul T-SQL curat pe foaie pentru toate cerințele de mai jos.

#### Enunțurile Testului (de proiectat pe ecran):
1. Creați tabelul `Student` și aplicați constrângeri unde este necesar:
   - `student_id` (`INT`)
   - `firstname` (`VARCHAR`)
   - `lastname` (`VARCHAR`)
   - `birthdate` (`DATE`)
2. Inserați 4 studenți în tabel.
3. Scrieți codul care va schimba data de naștere a unui student la alegere.
4. Scrieți codul care va șterge un student din tabel.
5. Scrieți codul care va afișa doar 2 studenți pe ecran.
6. Adăugați o coloană la tabel, la alegere.
7. Creați un `VIEW` care va afișa doar studenții născuți după o anumită dată.
8. Selectați toți studenții din tabel în ordinea vârstei, crescător.
9. Creați tabelul cu note — `Grades (grade_id, lesson, student_id, value)`.
10. Adăugați 10 note diferite, pentru studenți diferiți.
11. *(Bonus distractiv)* Top 3 plăcinte.

---

### Pasul 4: Baremul de Corectare & Greșeli Frecvente (15 min)

Soluțiile de referință în T-SQL pentru verificarea rapidă a foilor:

```sql
-- 1) Crearea tabelului Student cu constrangeri (atentie la dimensiunea VARCHAR(50))
CREATE TABLE Student (
    student_id INT PRIMARY KEY,
    firstname VARCHAR(50) NOT NULL,
    lastname VARCHAR(50) NOT NULL,
    birthdate DATE NOT NULL
);

-- 2) Inserarea a 4 studenti
INSERT INTO Student (student_id, firstname, lastname, birthdate) VALUES
(1, 'Andrei', 'Popescu', '2008-03-15'),
(2, 'Elena', 'Rusu', '2007-11-20'),
(3, 'Mihai', 'Ceban', '2009-01-10'),
(4, 'Ana', 'Moraru', '2008-07-05');

-- 3) Schimbarea datei de nastere a unui student (OBLIGATORIU cu WHERE!)
UPDATE Student
SET birthdate = '2008-04-01'
WHERE student_id = 1;

-- 4) Stergerea unui student (OBLIGATORIU cu WHERE!)
DELETE FROM Student
WHERE student_id = 4;

-- 5) Afisarea a doar 2 studenti (in T-SQL se foloseste TOP 2, nu LIMIT 2)
SELECT TOP 2 *
FROM Student;

-- 6) Adaugarea unei coloane la alegere
ALTER TABLE Student
ADD email VARCHAR(100);

-- 7) Crearea unui VIEW pentru studentii nascuti dupa o anumita data
CREATE VIEW RecentStudents
AS SELECT *
FROM Student
WHERE birthdate > '2008-01-01';

-- 8) Toti studentii in ordinea varstei, crescator (cel mai tanar -> cel mai mare)
-- CAPCANA: cel mai tanar are data de nastere cea MAI MARE -> ORDER BY birthdate DESC!
SELECT *
FROM Student
ORDER BY birthdate DESC;

-- 9) Crearea tabelului Grades cu PRIMARY KEY si FOREIGN KEY
CREATE TABLE Grades (
    grade_id INT PRIMARY KEY,
    lesson VARCHAR(50) NOT NULL,
    student_id INT NOT NULL FOREIGN KEY REFERENCES Student(student_id),
    value INT CHECK (value >= 1 AND value <= 10)
);

-- 10) Inserarea a 10 note diferite pentru studenti existenti (1, 2, 3)
INSERT INTO Grades (grade_id, lesson, student_id, value) VALUES
(1, 'Math', 1, 9),
(2, 'SQL', 1, 10),
(3, 'English', 1, 8),
(4, 'Math', 2, 10),
(5, 'SQL', 2, 9),
(6, 'History', 2, 7),
(7, 'Physics', 2, 8),
(8, 'Math', 3, 9),
(9, 'SQL', 3, 10),
(10, 'English', 3, 9);
```

**Puncte critice la corectare**:
- La **1)** și **9)**: elevii trebuie să specifice lungimea la `VARCHAR` (ex: `VARCHAR(50)`) și să lege `Grades.student_id` prin `FOREIGN KEY REFERENCES Student(student_id)`.
- La **3)** și **4)**: omiterea clauzei `WHERE` modifică sau șterge toți studenții.
- La **5)**: în T-SQL este `SELECT TOP 2`, nu `LIMIT 2`.
- La **8)**: atenție la capcana logică — ordine crescătoare a *vârstei* înseamnă ordine descrescătoare a *datei de naștere* (`ORDER BY birthdate DESC`).

---

### Pasul 5: Mini-Quiz Kahoot (15 min)

Rularea testului de 10 întrebări din Secțiunea 5 (`quiz.xlsx`).

---

## 5. Mini-Quiz Certiport ITS (10 Întrebări de Certificare)

### Întrebarea 1
Care comandă `ALTER TABLE` modifică tipul de date al unei coloane existente în T-SQL?
- A) `MODIFY COLUMN`
- B) `ALTER COLUMN` *(Corect)*
- C) `CHANGE COLUMN`
- D) `UPDATE COLUMN`
> **Explicație**: În T-SQL (SQL Server), schimbarea tipului de date se scrie cu `ALTER TABLE [tabel] ALTER COLUMN [coloana] [tip_nou];`.

---

### Întrebarea 2
Ce cuvânt cheie lipsește în `CREATE VIEW MercedesCars ___ SELECT * FROM Cars`?
- A) `IS`
- B) `TO`
- C) `AS` *(Corect)*
- D) `ON`
> **Explicație**: Definiția oricărui `VIEW` în T-SQL folosește obligatoriu `CREATE VIEW [nume] AS SELECT ...`.

---

### Întrebarea 3
Ce cuvânt cheie lipsește în `CREATE USER DavidOwner ___ LOGIN Davidan_owner`?
- A) `FOR` *(Corect)*
- B) `WITH`
- C) `FROM`
- D) `INTO`
> **Explicație**: Un `USER` de bază de date se leagă de un `LOGIN` de server prin `CREATE USER [user] FOR LOGIN [login];`.

---

### Întrebarea 4
Cum se apelează o procedură stocată `AddNewCar` în T-SQL?
- A) `RUN AddNewCar`
- B) `CALL AddNewCar`
- C) `EXECUTE AddNewCar` *(Corect)*
- D) `START AddNewCar`
> **Explicație**: În T-SQL, procedurile stocate se execută cu `EXECUTE` (sau prescurtat `EXEC`).

---

### Întrebarea 5
Ce clauză obligatorie declară tipul de date returnat de o funcție (`CREATE FUNCTION`)?
- A) `RETURNS` *(Corect)*
- B) `OUTPUT`
- C) `RESULT`
- D) `SELECTS`
> **Explicație**: În antetul funcției se declară tipul de retur cu `RETURNS [datatype]`, iar în corp se întoarce valoarea cu `RETURN [valoare]`.

---

### Întrebarea 6
Ce cuvânt cheie folosim pentru a da un nume explicit unei constrângeri în `CREATE TABLE`?
- A) `NAMED`
- B) `CONSTRAINT` *(Corect)*
- C) `RULE`
- D) `ALIAS`
> **Explicație**: Forma denumită a unei constrângeri este `CONSTRAINT [nume] PRIMARY KEY / FOREIGN KEY / CHECK (...)`.

---

### Întrebarea 7
Care este echivalentul T-SQL pentru `AUTO_INCREMENT` pe o cheie primară?
- A) `SEQUENCE`
- B) `AUTONUM`
- C) `IDENTITY` *(Corect)*
- D) `SERIAL`
> **Explicație**: În SQL Server (T-SQL), generarea automată a valorilor numerice pe cheia primară se face cu `IDENTITY`.

---

### Întrebarea 8
Ce comandă șterge o constrângere existentă numită `CHK_Age` de pe tabelul `Driver`?
- A) `DELETE CONSTRAINT`
- B) `REMOVE CONSTRAINT`
- C) `DROP CONSTRAINT` *(Corect)*
- D) `CLEAR CONSTRAINT`
> **Explicație**: Ștergerea unei constrângeri se face cu `ALTER TABLE Driver DROP CONSTRAINT CHK_Age;`.

---

### Întrebarea 9
Pentru a afișa studenții în ordinea **crescătoare a vârstei** (de la cel mai tânăr la cel mai mare), cum sortăm după `birthdate`?
- A) `ORDER BY birthdate DESC` *(Corect)*
- B) `ORDER BY birthdate ASC`
- C) `GROUP BY birthdate`
- D) `TOP 1 birthdate`
> **Explicație**: Studentul cel mai tânăr are data de naștere cea mai recentă (cea mai mare), deci sortăm `ORDER BY birthdate DESC`.

---

### Întrebarea 10
Ce comandă afișează doar primii 2 studenți din tabelul `Student` în T-SQL?
- A) `SELECT LIMIT 2 *`
- B) `SELECT FIRST 2 *`
- C) `SELECT TOP 2 *` *(Corect)*
- D) `SELECT MAX 2 *`
> **Explicație**: În T-SQL (SQL Server), limitarea numărului de rânduri afișate se scrie `SELECT TOP 2 * FROM Student;`.
