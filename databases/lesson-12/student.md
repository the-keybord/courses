# Fișă Recapitulativă: Lecția 12 [DB1.12]
## Indecși în T-SQL (`Clustered Index` & `Non-Clustered Index`)

---

### 1. Ce am învățat astăzi (Quick Review)
- **De ce folosim `Index`**: Un tabel poate avea multe coloane (ex: 30 – 40), dar nu toate sunt căutate. Punem `Index` doar pe coloanele căutate frecvent (ex: `title`, `author` în `Book`, sau `owner` în `Cars`).
- **Cum ajută un `Index`**: Ordonează coloana și permite căutarea mult mai rapidă (ca un raft ordonat față de unul neordonat).
- **`Clustered Index`**: Cel mai rapid, **1 per tabel**, folosit la cheia primară, **generat automat la `PRIMARY KEY`**.
- **`Non-Clustered Index`**: Mai puțin rapid decât `Clustered`, **mai multe per tabel**, folosit la restul coloanelor căutate frecvent.

---

### 2. Termeni Noi (Dicționar Rapid)

| Termen Tehnic | Semnificație pe Scurt | Exemplu T-SQL |
| :--- | :--- | :--- |
| **Index** | Ordonează o coloană pentru căutări mai rapide | `CREATE NONCLUSTERED INDEX ...` |
| **Clustered Index** | Maxim 1 per tabel, creat automat la `PRIMARY KEY` | `CREATE CLUSTERED INDEX ... ON Book(book_id)` |
| **Non-Clustered Index** | Multipli per tabel, pentru restul coloanelor căutate | `CREATE NONCLUSTERED INDEX ... ON Book(title)` |

---

### 3. Comparații Cheie

| `Clustered Index` | `Non-Clustered Index` |
| :--- | :--- |
| 1) Cel mai rapid | 1) Mai puțin rapid |
| 2) 1 per tabel | 2) Mai multe per tabel |
| 3) Se folosește la cheia primară | 3) Se folosește la restul coloanelor |
| 4) Se generează automat la `PRIMARY KEY` | — |

| Număr de Cărți | Raft Neordonat (Fără Index) | Raft Ordonat (Cu Index) |
| :--- | :--- | :--- |
| **100** | 100 pași | 7 pași |
| **1.000** | 1.000 pași | 10 pași |
| **1.000.000** | 1.000.000 pași | 20 pași |
| **1.000.000.000** | 1.000.000.000 pași | 30 pași |

---

### 4. Exemple Cheie de Cod T-SQL

```sql
CREATE CLUSTERED INDEX [index_name] ON Book(book_id);
CREATE NONCLUSTERED INDEX [index_name] ON Book(title);
CREATE NONCLUSTERED INDEX [index_name] ON Book(author);

-- Pentru: SELECT brand, model FROM Cars WHERE owner = 'Andrei';
CREATE NONCLUSTERED INDEX [index_name] ON Cars(owner);
```

---

### 5. Reguli de Aur & De Reținut
- **Maxim 1 `Clustered Index` per tabel**, generat automat atunci când definim `PRIMARY KEY`.
- **`Non-Clustered Index`** se pune pe coloanele folosite frecvent în `WHERE` (ex: `owner`, `title`, `author`).
- **Nu punem index pe toate coloanele** (ex: `comments`, `color`, `page_count`).
