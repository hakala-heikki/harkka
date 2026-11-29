# Projektin tilanne ja 20 p vaatimusten checklist

## 1. Valmiina (Perusta ja data)
- [x] Pelimaailma (`data/map.json`): 16 paikkaa (vaatimus 15+)
- [x] Esineet (`data/items.json`): 8 esinettä (vaatimus 7+)
- [x] Tietomallit (`models.py`): `Location`, `Item`, `Player` (`@dataclass`, ei globaaleja muuttujia)
- [x] Datan lataus ja virheenkäsittely (`storage.py`): `load_world`, `load_locations`, `load_items`, `resolve_data_path`
- [x] Yksikkötestit (`tests/test_storage.py`): 3/3 testiä menee läpi
- [x] Pääohjelman runko (`main.py`): käynnistys, virhetarkistus, `"bridge"`-aloitus, pääsilmukka
- [x] Käyttöliittymän perusrakenne (`ui.py`): `GameUI` (`Panel`, `Columns`, `Group`, `Prompt`)

## 2. Keskeneräiset korjaukset (`ui.py` ja `main.py`)
- [x] `ui.py` rivi 55–56: siirrä `self.clear_console()` ennen `self.console.print(...)`-kutsua (nyt ruutu pyyhkiytyy ennen syötettä)
- [x] `ui.py` rivi 38: korjaa `"Tricoder Data"` -> `"Tricorder Data"`
- [x] `ui.py` rivi 70: korvaa `"Kissa Errori"` asiallisella virheilmoituksella
- [x] `ui.py` sisällön näyttö: näytä huoneen kuvaus, `exits` ja huoneen `items` pääruudussa

## 3. Pelimoottori ja komentotulkki (`game.py`)
- [ ] Syötteen jäsentely (`parse_command`): 1–2 sanan komennot englanniksi + ilmoitus tuntemattomasta komennosta
- [ ] `quit` — lopettaa pelin hallitusti
- [ ] `look` / `examine` — näyttää huoneen tai esineen kuvauksen
- [ ] `go <direction>` (`north`, `east`, `south`, `west`, `up`, `down`) — liikkuminen ja `visited`-merkintä
- [ ] `take <item>` ja `drop <item>` — esineiden poimiminen ja pudottaminen
- [ ] `inventory` — näyttää mukana olevat esineet (esim. `rich.table.Table`)
- [ ] `help` — näyttää käytettävissä olevat komennot

## 4. Tehtävät ja pistelasku (15 p + 20 p vaatimus)
- [ ] Pistelaskujärjestelmä enimmäispistemäärään asti (esim. 100 p)
- [ ] Sivutehtävä 1: toimita `earl_grey` Ready Roomiin
- [ ] Sivutehtävä 2: käytä `medical_tricorder`ia Sickbayssa
- [ ] Päätehtävä: kerää ja asenna `isolinear_chip`, `hydrospanner` ja `dilithium_crystal` Main Engineeringissä / Warp Coressa -> pelin voittoilmoitus pisteineen

## 5. Tallennus ja lataus (20 p vaatimus)
- [ ] `save` ja `load` -komennot (`storage.py` + `game.py`)
- [ ] Koko pelitilan tallennus JSON-tiedostoon (pelaaja, inventaario, pisteet, suoritetut tehtävät, huoneiden `items` ja `visited`) ilman että pelaaja syöttää tiedostonimiä

## 6. Laatu, testaus ja dokumentaatio
- [ ] `flake8 --max-line-length=79 --max-doc-length=72 --exclude=.venv .` puhtaaksi (0 virhettä)
- [ ] Suomenkieliset docstringit kaikkiin tiedostoihin, luokkiin ja funktioihin/metodeihin (`main.py`, `game.py`, `ui.py`)
- [ ] Lisätestit `pytest`ille (pelilogiikka + `save`/`load`)
- [ ] Toteutusraportti (suunnittelu, tietorakenteet, Python-ominaisuudet, pohdinta)
- [ ] Peliohje tavalliselle käyttäjälle
- [ ] Ratkaisuohje (walkthrough)
