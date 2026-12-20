# Book Tracker

## Projectbeschrijving
Book Tracker is een command-lineapplicatie in Python waarmee je boeken kunt ontdekken en je eigen boekencollectie kunt beheren. **Book Void** is de algemene catalogus; **My Library** is je persoonlijke collectie. Boekgegevens en leesstatussen worden permanent bewaard in een SQLite-database.


##INITIALISATIE
1. Het project begon met main.py en book.py.
2. Daarna werd een Git-repository aangemaakt.
3. Deze README.md beschrijft de opstelling, context, functionaliteiten en installatie.
4. De code werd opgesplitst in modules voor boeken, bibliotheekbeheer en databasebewerkingen.

## Functionaliteiten
1. **Book Void:** beschikbare boeken uit de algemene catalogus bekijken.
2. **Toevoegen aan My Library:** een boek uit Book Void kiezen of zelf een boek invoeren.
3. **My Library bekijken:** je persoonlijke boekencollectie tonen.
4. **Reading List:** een boek de status `Reading` geven om aan te duiden dat je het leest.
5. **Archive:** een uitgelezen boek de status `Archive` geven.
6. **Dropped:** een boek waarmee je gestopt bent de status `Dropped` geven.
7. **Boek verwijderen:** een boek uit My Library verwijderen zonder het uit Book Void te verwijderen.
8. **CSV-export:** een rapport van My Library exporteren naar `exports/my_library.csv`.

Mogelijke persoonlijke statussen zijn: `Library`, `Reading`, `Archive` en `Dropped`.


## Installatie vanuit GitHub
Vereist: Python 3 met `venv` en `pip`, en toegang tot de gekloonde projectmap.

1. Kloon de GitHub-repository en open de map `Book_Tracker` in een terminal.
2. Maak een virtuele omgeving aan:
   ```powershell
   python -m venv venv
   ```
3. Installeer de vereiste packages zonder dat je de omgeving hoeft te activeren (Windows):
   ```powershell
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
   Op macOS/Linux kan dit met `./venv/bin/python -m pip install -r requirements.txt`.
4. Kopieer `config.example.json` naar `config.json` in de hoofdmap.
5. Controleer of `database/book_tracker.db` aanwezig is. Dit is de meegeleverde voorbeelddatabase. Als je de database op een andere plaats zet, pas dan `database_path` in `config.json` aan.
6. Start het programma vanuit de hoofdmap (Windows):
   ```powershell
   .\venv\Scripts\python.exe main.py
   ```
   Op macOS/Linux: `./venv/bin/python main.py`.

## Instellingenbestand en databasepad
Het bestand `config.json` wordt lokaal aangemaakt op basis van `config.example.json` en **mag niet in Git worden opgenomen**.

Inhoud van `config.example.json`:
```json
{
  "database_path": "database/book_tracker.db"
}
```

Het pad is relatief ten opzichte van de hoofdmap van het project. De Python-code in `database/database.py` leest deze instelling in en bouwt het absolute pad op vanuit de projectmap, niet vanuit de working directory van Spyder. Daardoor werkt het project ook na klonen op een andere computer. Gebruik een andere locatie door de waarde van `database_path` te wijzigen.

**Belangrijk:** De code moet daadwerkelijk `config.json` inlezen. Een vast Windows-pad zoals `C:\PythonScript\Book_Tracker\database\book_tracker.db` mag niet meer in `database.py` staan.

## Databaseopbouw
SQLite gebruikt het bestand `database/book_tracker.db` met minstens twee tabellen:

- **`books`**: `id` (primary key), `title`, `author`, `genre`, `year`. Bevat de algemene boekgegevens voor Book Void.
- **`my_library`**: `id` (primary key), `book_id` (unieke verwijzing naar `books.id`), `status`. Bevat de persoonlijke selectie en leesstatus.

De koppeling gebeurt via `my_library.book_id = books.id`. Met een SQL `JOIN` worden de boekgegevens en persoonlijke status samen opgehaald. `INSERT`, `UPDATE` en `DELETE` zorgen voor permanente wijzigingen; `SELECT` haalt gegevens op. De applicatie gebruikt placeholders voor SQL-parameters.

## CSV-rapport
Open in het programma **My Library** en kies **Exporteer My Library naar CSV**. Het rapport verschijnt in `exports/my_library.csv` met de kolommen `ID`, `Title`, `Author`, `Genre`, `Year` en `Status`. Het CSV-bestand kan bijvoorbeeld in Excel worden geopend.

## Gebruikte modules
De applicatie gebruikt onder andere `sqlite3`, `csv`, `json` en `os` uit de Python-standaardbibliotheek. Het bestand `requirements.txt` wordt vanuit de virtuele omgeving gegenereerd met `pip freeze > requirements.txt`. Het kan leeg zijn wanneer geen externe packages nodig zijn.
