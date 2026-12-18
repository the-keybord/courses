# Fișă Recapitulativă: Lecția 13 [DB1.13]
## Sintaxă DDL (Toate Obiectele) & Constrângeri în T-SQL

---

### 1. Ce am recapitulat astăzi (Quick Review)
- **Obiectele DDL**: `DATABASE`, `TABLE`, `VIEW`, `FUNCTION`, `PROCEDURE`, `LOGIN`, `USER`, `INDEX`.
- **Cele 5 operații `ALTER TABLE`**: `ADD`, `DROP COLUMN`, `ALTER COLUMN`, `ADD CONSTRAINT`, `DROP CONSTRAINT`.
- **Ștergerea obiectelor (`DROP`)**: `DROP TABLE`, `DROP VIEW`, `DROP DATABASE`, `DROP FUNCTION`, `DROP PROCEDURE`, `DROP INDEX [nume] ON [tabel]`.
- **Constrângeri (`Constraints`)**: `PRIMARY KEY`, `FOREIGN KEY`, `CHECK` (fiecare poate fi scrisă în 3 moduri: pe coloană, la nivel de tabel sau cu `CONSTRAINT [nume]`), plus `NOT NULL`, `DEFAULT`, `UNIQUE`, `IDENTITY`.

---

### 2. Termeni & Sintaxă Rapidă DDL

| Obiect DDL | Tipar `CREATE` în T-SQL |
| :--- | :--- |
| **`DATABASE`** | `CREATE DATABASE [name]; USE [name];` |
| **`TABLE`** | `CREATE TABLE [name] ([col] [datatype] [constraint], ...);` |
| **`VIEW`** | `CREATE VIEW [name] AS SELECT ... FROM [table] WHERE ...;` |
| **`FUNCTION`** | `CREATE FUNCTION [name] (@p [type]) RETURNS [type] AS BEGIN RETURN ...; END;` |
| **`PROCEDURE`** | `CREATE PROCEDURE [name] @p [type] AS BEGIN ... END;` (apel: `EXEC [name] ...`) |
| **`LOGIN`** | `CREATE LOGIN [name] WITH PASSWORD = '[pass]';` |
| **`USER`** | `CREATE USER [user] FOR LOGIN [login];` |
| **`INDEX`** | `CREATE [CLUSTERED \| NONCLUSTERED] INDEX [name] ON [table]([col]);` |

---

### 3. Cele 3 Moduri de Scriere pentru Constrângeri

| Constrângere | 1) Pe coloană | 2) La nivel de tabel | 3) Cu nume explicit (`CONSTRAINT`) |
| :--- | :--- | :--- | :--- |
| **`PRIMARY KEY`** | `car_id INT PRIMARY KEY` | `PRIMARY KEY (car_id, owner_id)` | `CONSTRAINT PK_Car PRIMARY KEY (car_id)` |
| **`FOREIGN KEY`** | `driver_id INT FOREIGN KEY REFERENCES Driver(driver_id)` | `FOREIGN KEY (driver_id) REFERENCES Driver(driver_id)` | `CONSTRAINT FK_Car_Driver FOREIGN KEY (driver_id) REFERENCES Driver(driver_id)` |
| **`CHECK`** | `age INT CHECK (age >= 18)` | `CHECK (age >= 18 OR permission = 'true')` | `CONSTRAINT CHK_Age CHECK (age >= 18)` |

Alte constrângeri esențiale:
- **`NOT NULL`**: `driver_id INT NOT NULL`
- **`DEFAULT`**: `birthday DATE DEFAULT '2001-06-05'`
- **`UNIQUE`**: `phone_number VARCHAR(10) UNIQUE`
- **`IDENTITY`**: generează automat valori pentru cheia primară (`car_id INT IDENTITY(1,1) PRIMARY KEY`).

---

### 4. Exemple Cheie `ALTER TABLE` & `DROP`

```sql
ALTER TABLE Cars ADD color VARCHAR(20);
ALTER TABLE Cars DROP COLUMN color;
ALTER TABLE Cars ALTER COLUMN name VARCHAR(50);
ALTER TABLE Cars ADD CONSTRAINT UQ_Car_Name UNIQUE (name);
ALTER TABLE Cars DROP CONSTRAINT UQ_Car_Name;

ALTER VIEW MercedesCars AS SELECT car_id, name FROM Cars WHERE name LIKE '%Mercedes%';
DROP TABLE Cars;
DROP VIEW MercedesCars;
```

---

### 5. Reguli de Aur pentru Testul pe Foaie & Examen
- **Nu uitați lungimea la `VARCHAR`**: scrieți mereu `VARCHAR(50)`, nu simplu `VARCHAR`.
- **`WHERE` obligatoriu la `UPDATE` și `DELETE`**: altfel modificați/ștergeți tot tabelul.
- **`TOP 2`, nu `LIMIT 2`**: în T-SQL limitarea se scrie imediat după `SELECT`.
- **Capcana vârstei**: ordinea crescătoare a vârstei (cel mai tânăr primul) înseamnă `ORDER BY birthdate DESC`.
