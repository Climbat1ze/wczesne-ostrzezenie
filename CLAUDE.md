# Wczesne Ostrzeżenie

Publiczny pulpit sygnałów zagrożenia wobec Polski i Bałtów (Python + RSS, GitHub Actions co 2 godziny, strona w GitHub Pages). Opis działania: `README.md`, routing zadań: `CONTEXT.md`, plany: `docs/`.

## Reguły globalne (linki, nie kopie)
Reguły rozmowy wczytują się z `~/.claude/CLAUDE.md`. Reguły pracy w repo:

@~/.claude/rdzen/reguly/praca_w_repo.md

Brak `~/.claude/rdzen`: `git clone https://github.com/Climbat1ze/claude-rdzen.git ~/.claude/rdzen` (repo prywatne; w sesji bez dostępu pracuj według tego pliku).

Nie obowiązują tu: rejestr projektów i dane prywatne z innych repo. To repo jest publiczne.

## Reguły tego repo
- **Publiczne repo.** Żadnych wartości sekretów, adresów odbiorców maili ani danych osób w plikach i commitach; tylko nazwy zmiennych (`SMTP_USER`, `SMTP_PASS`, `MAIL_DO`, token Claude).
- Stan i decyzje projektu: `CHANGELOG.md`, `docs/`. Opis projektu, decyzje i log z okresu przed przeniesieniem (do 2026-11-05) zostają w prywatnym repo właściciela, nie tutaj: od 2026-11-02 publiczna jest tylko aplikacja, bo tamte pliki mają dane prywatne (stan z 2026-11-20).
