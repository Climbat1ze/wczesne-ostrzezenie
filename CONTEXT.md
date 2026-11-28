# Routing: Wczesne Ostrzeżenie

Publiczne repo: aplikacja w Pythonie (`app/`), statyczna strona (`strona/`), testy (`tests/`) i automaty GitHub Actions. Stan działającej aplikacji żyje na gałęzi `dane`, nie na `main`. Opis działania i pełna lista ustawień: `README.md`.

## Dokąd z zadaniem

| Zadanie | Wejścia (co przeczytać) | Gdzie pracować | Wyjście |
|---|---|---|---|
| Zmiana aplikacji (nowa funkcja, poprawka) | `docs/change_requests.md`, `CHANGELOG.md`, `app/WERSJA` | zgłoszenie zmiany (formularz issue) → decyzja właściciela → pull request | kod w `app/`, nowa wersja w `app/WERSJA`, wpis w `CHANGELOG.md` i w rejestrze zgłoszeń |
| Wzorce dopasowania i wykluczenia kategorii | `app/wskazniki.yaml`, `tests/dane/przypadki.jsonl` | `app/wskazniki.yaml`; progi, wagi i flagi kategorii zmienia tylko właściciel (strażnik `app/straznik.py` zatrzymuje PR) | PR z wynikiem testów regresji |
| Źródła RSS (dodanie, ocena, przegląd) | `app/zrodla.yaml`, `app/ostrzezenie.py zrodla` | `python ostrzezenie.py zrodla lista` (`testuj`, `dodaj`, `ocen`, `status`, `przeglad`) | `app/zrodla.yaml` (nowe źródło: 30 dni próby) |
| Klasyfikacja i liczenie WW | `app/ostrzezenie.py`, `app/intencja.py`, `app/jakosc.py`, `app/samouczenie.py` | `app/` | testy w `tests/` |
| Tłumaczenie nagłówków, budżet wywołań Claude | `app/tlumacz.py`, `app/koszty.py`, `app/claude_cli.py` | `app/` | — |
| Skan na żądanie i weryfikacja linku | `app/zgloszenia.py`, workflow `zgloszenia.yml` | issue `skan`; historia zgłoszeń na gałęzi `zgloszenia` | komentarz z werdyktem w issue |
| Bezpieczeństwo linków | `app/linki.py`, `app/linki_wyjatki.yaml`, workflow `linki-virustotal.yml` | `app/` | `dane/linki_odrzucone.jsonl`, issue `bezpieczenstwo` |
| Maile z alarmami i raport tygodniowy | `app/poczta.py`, `app/utrzymanie.py`, sekcja „Maile” w `README.md` | `app/`; odbiorcy tylko w sekretach | — |
| Strona i metodyka dla czytelnika | `strona/index.html`, `strona/metodyka.html` | `strona/` | publikacja na GitHub Pages przy przebiegu |
| Plan rozwoju | `docs/plan_ulepszen_2026-11-02.md` | `docs/` | — |
| Awaria, przerwa w danych | workflow `czuwanie.yml`, issue z etykietą `przerwa`, gałąź `dane` | — | — |

## Automaty (`.github/workflows/`)
`ostrzezenie.yml` (co godzinę, główny przebieg, w poniedziałek przegląd źródeł i raport), `czuwanie.yml` (pilnuje świeżości danych), `autoulepszanie.yml` (propozycje wzorców jako PR do przeglądu), `zgloszenia.yml` (skany na żądanie), `linki-virustotal.yml` (poniedziałek), `przeglad-bezpieczenstwa.yml` (1. dzień miesiąca), `testy.yml` i `codeql.yml` (każdy push i PR). Nie włączaj, nie wyłączaj i nie zmieniaj ich bez polecenia właściciela.

## Granice
- Repo publiczne: żadnych wartości sekretów, adresów odbiorców ani danych osób; tylko nazwy zmiennych.
- Uruchomienie lokalne i testy: sekcja „Uruchomienie lokalne” w `README.md`.
