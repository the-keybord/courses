# Lecția 12 [DB1.12]: Indecși în T-SQL (`Clustered Index` & `Non-Clustered Index`) & Practică de Examen

---

## 1. Informații Generale & Obiective Certiport

- **Cod Lecție**: DB1.12
- **Modul**: Indecși în T-SQL (Ultima lecție teoretică) & Pregătire Examen Certiport
- **Vârsta Țintă**: 15 – 18 ani (Liceu / Pregătire Examen Certiport ITS Databases & BAC)
- **Durată Totală**: 120 minute (2 ore)
- **Mediu de Lucru Practic**: [OneCompiler - SQL Server (T-SQL)](https://onecompiler.com/sqlserver)
- **Aliniere Certiport ITS Databases**:
  - **Domain 1: Database Design** — Rolul indecșilor, `Clustered Index` (generat automat la `PRIMARY KEY`, maxim 1 per tabel) vs `Non-Clustered Index` (multipli per tabel, pentru restul coloanelor căutate frecvent).
  - **Domain 2: Database Object Management using DDL** — Sintaxa `CREATE CLUSTERED INDEX` și `CREATE NONCLUSTERED INDEX`.
- **Format Didactic**: Partea teoretică este scurtă și concisă (~35 min), strict pe conceptele de bază ale indecșilor, pentru a lăsa cea mai mare parte a lecției (~70 min) dedicată practicii de examen Certiport.

### Întrebări Esențiale:
1. Cum decidem pe ce coloane ale unui tabel merită să punem un `Index`?
2. De ce găsim datele mult mai rapid când sunt ordonate cu un `Index` (raft neordonat vs raft ordonat)?
3. Care este diferența dintre `Clustered Index` și `Non-Clustered Index` și cum se creează în T-SQL?

### Resurse & Linkuri Utile
- **Compilator Online T-SQL (OneCompiler)**: https://onecompiler.com/sqlserver
- **Documentație Microsoft T-SQL (CREATE INDEX)**: https://learn.microsoft.com/en-us/sql/t-sql/statements/create-index-transact-sql
- **Kahoot**: https://kahoot.com/

---

## 2. Pregătirea Lecției (Checklist Profesor)

- [ ] Exemplul tabelului `Book` și comparația raft neordonat vs raft ordonat pregătite pentru tablă.
- [ ] Exemplul `Cars` (`WHERE owner = 'Andrei'`) pregătit pentru demonstrație.
- [ ] Setul de teste / exerciții de pregătire pentru examenul Certiport pregătit pentru partea a doua a lecției.
- [ ] Fișierul `student.md` și `quiz.xlsx` (importat în Kahoot) pregătite.

---

## 3. Planul de Desfășurare (Timeline 120 min)

| Interval | Etapă | Activitate Principală |
| :---: | :--- | :--- |
| **00:00 – 00:10** | **1. Exemplul `Book` & De Ce Folosim Indecși** | Un tabel (ex: `Book`) poate avea 30 – 40 de coloane, dar nu toate se caută. Alegem coloanele căutate frecvent (`book_id`, `title`, `author`). |
| **00:10 – 00:20** | **2. Cum Funcționează un Index (Raftul Neordonat vs Ordonat)** | Comparația numărului de pași pe un raft cu 100, 1.000, 1.000.000 și 1.000.000.000 de cărți. |
| **00:20 – 00:35** | **3. `Clustered` vs `Non-Clustered`, Sintaxă & Exemplul `Cars`** | Cele 2 tipuri de indecși, generarea automată la `PRIMARY KEY`, sintaxa `CREATE ... INDEX` și exercițiul pe tabelul `Cars`. |
| **00:35 – 01:45** | **4. Practică de Examen Certiport ITS Databases** | Rezolvarea testelor și exercițiilor de pregătire pentru examenul de certificare. |
| **01:45 – 02:00** | **5. Mini-Quiz Kahoot (`quiz.xlsx`)** | Verificare rapidă pe noțiunile despre indecși (10 întrebări). |

---

## 4. Ghid Didactic Pas cu Pas (Teacher's Master Guide)

### Pasul 1: Exemplul `Book` — Care Coloane Merită Index? (10 min)

Aceasta este ultima lecție teoretică a cursului. Explicăm indecșii simplu, pe exemplul tabelului `Book` dintr-o bibliotecă.

Un tabel real poate avea 30 – 40 de coloane diferite, dar nu toate aceste coloane sunt căutate. De fiecare dată când creăm un tabel, trebuie să ne gândim care câmpuri vor fi căutate des (pe ele punem **index**) și care nu merită un tratament special.

| `book_id` | `title` | `author` | `isbn` | `year` | `comments` | `color` | `page_count` |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| `1` | `Ion` | `Liviu Rebreanu` | `21e32r241213` | `2012` | `Very good book` | `Red` | `256` |

- **Punem index**: pe `book_id` (cheie primară), `title` și `author` (cele mai căutate coloane).
- **Nu punem index**: pe `comments`, `color`, `page_count` (nu se caută frecvent după ele).

---

### Pasul 2: De Ce Funcționează un Index? (Raftul Neordonat vs Ordonat) (10 min)

Imaginați-vă un raft cu 100 de cărți:
- **Dacă raftul este neordonat (fără index)**: pentru a găsi o carte trebuie să le verificăm una câte una — până la 100 de pași.
- **Dacă raftul este ordonat (cu index)**: cărțile sunt sortate (ex: alfabetic), deci le putem căuta mult mai rapid, fără să verificăm fiecare carte pe rând.

**Indexul exact la asta ajută**: ordonează coloana și permite căutarea mult mai rapidă:

| Număr de Cărți | Raft Neordonat (Fără Index) | Raft Ordonat (Cu Index) |
| :--- | :--- | :--- |
| **100 cărți** | 100 pași | **7 pași** |
| **1.000 cărți** | 1.000 pași | **10 pași** |
| **1.000.000 cărți** | 1.000.000 pași | **20 pași** |
| **1.000.000.000 cărți** | 1.000.000.000 pași | **30 pași** |

---

### Pasul 3: `Clustered Index` vs `Non-Clustered Index`, Sintaxă & Exemplul `Cars` (15 min)

Fără a intra în detalii interne, reținem cele 2 tipuri de indecși și modul în care se creează:

| `Clustered Index` | `Non-Clustered Index` |
| :--- | :--- |
| 1) Cel mai rapid | 1) Mai puțin rapid |
| 2) **1 per tabel** | 2) **Mai multe per tabel** |
| 3) Se folosește la **cheia primară** | 3) Se folosește la **restul coloanelor** |
| 4) **Se generează automat la `PRIMARY KEY`** | — |

#### Sintaxa T-SQL de creare:

```sql
CREATE CLUSTERED INDEX [index_name] ON Book(book_id);
CREATE NONCLUSTERED INDEX [index_name] ON Book(title);
CREATE NONCLUSTERED INDEX [index_name] ON Book(author);
```

*(De subliniat: dacă tabelul `Book` are deja `PRIMARY KEY` pe `book_id`, `Clustered Index` este deja creat automat — nu îl mai creăm manual, altfel SQL Server va da eroare deoarece nu pot exista 2 `Clustered Index`-uri pe același tabel.)*

#### Exemplu practic de decizie (`Cars`):

```sql
SELECT brand, model
FROM Cars
WHERE owner = 'Andrei';
```

- Căutarea (`WHERE`) se face pe coloana `owner` -> creăm **`NONCLUSTERED INDEX` pe coloana `owner`**:

```sql
CREATE NONCLUSTERED INDEX IX_Cars_Owner ON Cars(owner);
```

---

### Pasul 4: Practică de Examen Certiport ITS Databases (70 min)

Restul lecției este dedicat rezolvării testelor și exercițiilor de pregătire pentru examenul Certiport ITS Databases (recapitulare practică pe toate subiectele cursului).

---

### Pasul 5: Mini-Quiz Kahoot (15 min)

Rularea testului de 10 întrebări din Secțiunea 5 (`quiz.xlsx`).

---

## 5. Mini-Quiz Certiport ITS (10 Întrebări de Certificare)

### Întrebarea 1
Care este rolul principal al unui `Index` într-un tabel SQL?
- A) Criptează parolele
- B) Accelerează căutările *(Corect)*
- C) Șterge duplicatele
- D) Creează backup
> **Explicație**: Un `Index` ordonează valorile unei coloane pentru a permite căutarea mult mai rapidă.

---

### Întrebarea 2
Pe un raft ordonat (cu index) de 1.000.000 de cărți, câți pași sunt necesari aproximativ pentru a găsi o carte?
- A) 20 pași *(Corect)*
- B) 500 pași
- C) 1.000 pași
- D) 1.000.000 pași
> **Explicație**: Cu index (ordonare), căutarea într-un milion de elemente necesită aproximativ 20 de pași, față de 1.000.000 fără index.

---

### Întrebarea 3
Câte `Clustered Index`-uri poate avea cel mult un singur tabel în SQL Server?
- A) Niciunul
- B) Maxim 1 *(Corect)*
- C) Maxim 2
- D) Nelimitat
> **Explicație**: Un tabel poate avea cel mult 1 `Clustered Index`.

---

### Întrebarea 4
Când se generează automat un `Clustered Index` în SQL Server?
- A) La `PRIMARY KEY` *(Corect)*
- B) La `FOREIGN KEY`
- C) La `NOT NULL`
- D) La `DEFAULT`
> **Explicație**: `Clustered Index` se generează automat atunci când definim o cheie primară (`PRIMARY KEY`).

---

### Întrebarea 5
Câte `Non-Clustered Index`-uri putem crea pe același tabel?
- A) Doar unul
- B) Niciunul
- C) Mai multe *(Corect)*
- D) Maxim două
> **Explicație**: Putem crea mai multe `Non-Clustered Index`-uri pe același tabel, pentru restul coloanelor căutate frecvent.

---

### Întrebarea 6
Care dintre cele două tipuri de indecși este cel mai rapid?
- A) `Non-Clustered Index`
- B) `Clustered Index` *(Corect)*
- C) `View Index`
- D) `Table Scan`
> **Explicație**: `Clustered Index` este cel mai rapid tip de index.

---

### Întrebarea 7
Pentru interogarea `SELECT brand, model FROM Cars WHERE owner = 'Andrei'`, pe ce coloană creăm `Non-Clustered Index`?
- A) `brand`
- B) `model`
- C) `owner` *(Corect)*
- D) `car_id`
> **Explicație**: Filtrarea se face în `WHERE` pe coloana `owner`, deci creăm `NONCLUSTERED INDEX` pe `owner`.

---

### Întrebarea 8
Care este sintaxa T-SQL corectă pentru a crea un `Non-Clustered Index` pe coloana `title` din tabelul `Book`?
- A) `ADD INDEX title`
- B) `CREATE NONCLUSTERED INDEX` *(Corect)*
- C) `INSERT INDEX ON`
- D) `ALTER INDEX ADD`
> **Explicație**: Sintaxa corectă este `CREATE NONCLUSTERED INDEX [index_name] ON Book(title);`.

---

### Întrebarea 9
Ce se întâmplă dacă rulăm `CREATE CLUSTERED INDEX` pe un tabel care are deja `PRIMARY KEY`?
- A) Se înlocuiește cheia
- B) Apar 2 indecși
- C) Eroare SQL Server *(Corect)*
- D) Se șterge tabelul
> **Explicație**: `PRIMARY KEY` creează deja automat un `Clustered Index`, iar un tabel poate avea cel mult unul.

---

### Întrebarea 10
În tabelul `Book`, pe ce coloane NU merită să punem index de obicei?
- A) `book_id`
- B) `title`
- C) `author`
- D) `comments` *(Corect)*
> **Explicație**: Coloanele care nu sunt căutate frecvent (`comments`, `color`, `page_count`) nu necesită index.
