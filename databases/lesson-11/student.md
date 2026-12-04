# Fișă Recapitulativă: Lecția 11 [DB1.11]
## Practică Intensivă Multi-Table JOINs (`Person-Card-Bank` & `Factory`)

---

### 1. Ce am învățat astăzi (Quick Review)
- **JOIN pe 3 tabele**: Putem înlănțui mai multe clauze `JOIN` în același `SELECT` trecând prin tabelul de legătură din mijloc (`Person -> Card -> Bank` sau `Machine -> Assignment -> Operator`).
- **Tabel de legătură (`Junction Table`)**: Când două entități au o relație Many-to-Many (`M:N`), folosim un tabel intermediar (`Assignment`) care conține cheile străine către ambele tabele (`MachineID`, `OperatorID`).
- **Găsirea elementelor neasociate**: Combinăm `LEFT JOIN` cu `WHERE right_table.ID IS NULL` pentru a identifica rândurile fără pereche.
- **Numărare corectă pe `LEFT JOIN`**: Folosim `COUNT(right_col)` împreună cu `GROUP BY` pentru a obține `0` la elementele neasociate (nu `COUNT(*)`).
- **Extracția maximului (`TOP 1`)**: Combinăm `GROUP BY`, `ORDER BY ... DESC` și `SELECT TOP 1` pentru a găsi elementul cu cele mai multe asocieri.

---

### 2. Termeni Noi (Dicționar Rapid)

| Termen Tehnic | Semnificație pe Scurt | Exemplu T-SQL |
| :--- | :--- | :--- |
| **Multi-Table JOIN** | Înlănțuirea a 2 sau mai multe clauze `JOIN` | `FROM A JOIN B ON ... JOIN C ON ...` |
| **Junction Table** | Tabel intermediar pentru relații `M:N` | `Assignment (ID, MachineID, OperatorID)` |
| **Unmatched Rows** | Rânduri fără corespondent în tabelul asociat | `LEFT JOIN Assignment a ... WHERE a.ID IS NULL` |
| **TOP N** | Clauză T-SQL care returnează primele `N` rânduri | `SELECT TOP 1 ... ORDER BY ... DESC` |

---

### 3. Comparații Cheie: `COUNT(*)` vs `COUNT(col)` pe `LEFT JOIN`

| Funcție | Comportament pe `LEFT JOIN` fără potrivire (`NULL`) | Când o folosim? |
| :--- | :--- | :--- |
| **`COUNT(*)`** | Numără rândul chiar dacă dreapta e `NULL` (returnează `1`) | Total rânduri dintr-un tabel simplu (`Operator`) |
| **`COUNT(a.OperatorID)`** | Ignoră valorile `NULL` (returnează corect `0`) | Numărarea asocierilor reale după `LEFT JOIN` |

---

### 4. Exemple Cheie de Cod T-SQL

```sql
-- 1. Unirea a 3 tabele (Person + Card + Bank)
SELECT p.name AS PersonName, c.name AS CardName, b.name AS BankName
FROM Person p
LEFT JOIN Card c ON p.person_id = c.Owner_id
LEFT JOIN Bank b ON c.Bank_id = b.bank_id;

-- 2. Unirea a 3 tabele printr-un Junction Table (Factory)
SELECT m.Name AS MachineName, o.Name AS OperatorName
FROM Assignment a
INNER JOIN Machine m ON a.MachineID = m.ID
INNER JOIN Operator o ON a.OperatorID = o.ID;

-- 3. Utilaje fara niciun operator repartizat
SELECT m.Name AS MachineName
FROM Machine m
LEFT JOIN Assignment a ON m.ID = a.MachineID
WHERE a.ID IS NULL;

-- 4. Utilajul cu cei mai multi operatori (JOIN + GROUP BY + TOP 1)
SELECT TOP 1 m.Name AS MachineName, COUNT(a.OperatorID) AS OperatorCount
FROM Machine m
INNER JOIN Assignment a ON m.ID = a.MachineID
GROUP BY m.Name
ORDER BY OperatorCount DESC;
```

---

### 5. Reguli de Aur & De Reținut
- **Pornire corectă la `LEFT JOIN`**: Puneți întotdeauna în `FROM` tabelul din care vreți să păstrați **toate** rândurile (ex: `FROM Machine m LEFT JOIN ...`).
- **Atenție la `LEFT JOIN` în lanț**: Dacă prima legătură este `LEFT JOIN`, păstrați `LEFT JOIN` și la a doua legătură, altfel un `INNER JOIN` ulterior elimină rândurile cu `NULL`.
- **Folosiți mereu aliasuri**: La `JOIN` pe tabele cu coloane identice (`ID`, `Name`), prefixați coloanele cu aliasul tabelului (`m.Name`, `o.Name`).
- **`TOP 1`, nu `LIMIT 1`**: În T-SQL (SQL Server), limitarea rezultatelor se scrie exclusiv cu `TOP N` imediat după `SELECT`.
