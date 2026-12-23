"""Nazwa głównego wskaźnika (2.1.2): dawne skróty dnia dostają nazwę „indeks zagrożenia”, reszta tekstu bez zmian."""
import ostrzezenie as o


def test_stare_skroty_dostaja_nowa_nazwe(tmp_path, monkeypatch):
    monkeypatch.setattr(o, "DANE", tmp_path)
    (tmp_path / "skroty").mkdir()
    stary = tmp_path / "skroty" / "2026-11-02.md"
    # „xyz” stoi w miejscu dawnej nazwy: wzór łapie dowolne słowo po „współczynnik” w pierwszym zdaniu skrótu
    stary.write_text("# Skrót dnia 2026-11-02\n\n- Poziom: spokojnie, współczynnik xyz 24/100. Wobec tygodnia: wzrost +20.\n"
                     "- Współczynnik korelacji w innym zdaniu zostaje.\n", encoding="utf-8")
    nowy = tmp_path / "skroty" / "2026-12-23.md"
    nowy.write_text("- Poziom: uwaga, indeks zagrożenia 41/100.\n", encoding="utf-8")

    assert o.ujednolic_nazwe_w_skrotach() == 1
    tekst = stary.read_text(encoding="utf-8")
    assert "- Poziom: spokojnie, indeks zagrożenia 24/100. Wobec tygodnia: wzrost +20." in tekst
    assert "Współczynnik korelacji w innym zdaniu zostaje." in tekst
    assert nowy.read_text(encoding="utf-8") == "- Poziom: uwaga, indeks zagrożenia 41/100.\n"
    assert o.ujednolic_nazwe_w_skrotach() == 0   # drugi przebieg nic nie zmienia


def test_skrot_dnia_uzywa_nowej_nazwy():
    import inspect
    assert "indeks zagrożenia {w['indeks']:.0f}/100" in inspect.getsource(o)
