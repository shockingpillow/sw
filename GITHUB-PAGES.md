# Ανέβασμα του site «SW» στο GitHub Pages

Ο φάκελος αυτός είναι ολόκληρο το site, έτοιμο για ανέβασμα. Δεν χρειάζεται build ή εγκατάσταση.

## Τι υπάρχει μέσα

| Αρχείο / φάκελος | Τι είναι | Ανεβαίνει; |
|---|---|---|
| `index.html` | όλο το site | ναι |
| `assets/` | φωτογραφίες, εικονίδια, γραμματοσειρές | ναι |
| `content/` | κείμενα και στοιχεία των projects | ναι |
| `.nojekyll` | λέει στο GitHub να σερβίρει τα αρχεία όπως είναι | ναι |
| `.pages.yml` | ρυθμίσεις για το Pages CMS (online διαχείριση) | ναι |
| `README-CMS.md` | οδηγίες για τη διαχείριση | προαιρετικά |
| `admin.py`, `admin/`, `admin-windows.bat` | τοπική διαχείριση στον υπολογιστή σου | προαιρετικά (δεν επηρεάζουν το site) |

Τα αρχεία που ξεκινούν με τελεία (`.nojekyll`, `.pages.yml`) είναι κρυφά στο Mac. Στο Finder πάτα **Cmd + Shift + .** για να φανούν.

## Βήματα (μία φορά)

1. **Λογαριασμός:** φτιάξε δωρεάν λογαριασμό στο github.com, αν δεν έχεις.
2. **Repository:** πάνω δεξιά **+ → New repository**.
   - Όνομα: π.χ. `sw` (ή `<username>.github.io`, για να είναι το site στη ρίζα: `https://<username>.github.io/`).
   - **Public**.
   - Μην προσθέσεις README. Πάτα **Create repository**.
3. **Ανέβασμα:** στη σελίδα του repository πάτα **uploading an existing file** (ή **Add file → Upload files**).
   - Σύρε μέσα **όλο το περιεχόμενο** του φακέλου `SW-site`: τα αρχεία και τους φακέλους `assets`, `content`, `admin`. Όχι τον ίδιο τον φάκελο `SW-site`: το `index.html` πρέπει να είναι στη ρίζα του repository.
   - Βεβαιώσου ότι ανέβηκαν και τα κρυφά `.nojekyll` και `.pages.yml`. Αν δεν φαίνονται, φτιάξ' τα με **Add file → Create new file**: όνομα `.nojekyll` (κενό αρχείο) και `.pages.yml` (επικόλλησε το περιεχόμενο).
   - Κάτω κάτω πάτα **Commit changes**.
4. **Ενεργοποίηση:** **Settings → Pages**.
   - Source: **Deploy from a branch**.
   - Branch: **main**, φάκελος **/ (root)** → **Save**.
5. Σε 1–2 λεπτά το site είναι online στο:
   - `https://<username>.github.io/sw/` (αν το repository λέγεται `sw`), ή
   - `https://<username>.github.io/` (αν λέγεται `<username>.github.io`).

## Δικό σου domain (π.χ. salasidis.com)

1. Αγόρασε το domain (Namecheap, Porkbun, ή Papaki για .gr).
2. Στο GitHub: **Settings → Pages → Custom domain** → γράψε το domain → **Save**. Το GitHub φτιάχνει μόνο του ένα αρχείο `CNAME` στο repository.
3. Στις ρυθμίσεις DNS του registrar πρόσθεσε:
   - για το `salasidis.com`: τέσσερις εγγραφές **A** προς
     `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - για το `www.salasidis.com`: μία εγγραφή **CNAME** προς `<username>.github.io`
4. Όταν ενεργοποιηθεί (από λίγα λεπτά έως μερικές ώρες), τσέκαρε **Enforce HTTPS** στο ίδιο σημείο.

## Αλλαγές αργότερα

- **Κείμενα, projects, φωτογραφίες:** από το Pages CMS (app.pagescms.org, είσοδος με GitHub), όπως περιγράφει το `README-CMS.md`. Κάθε Save ενημερώνει το site σε 1–2 λεπτά.
- **Σχεδιασμός / κώδικας:** ανέβασε το νέο `index.html` με **Add file → Upload files** και κάνε Commit. Το παλιό αντικαθίσταται.
- Αν μια αλλαγή δεν φαίνεται, κάνε refresh με **Cmd + Shift + R** (ο browser κρατά παλιά αντίγραφα).
