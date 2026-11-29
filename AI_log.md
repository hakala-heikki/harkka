# AI-keskusteluloki (Harkka-projekti)

Tähän tiedostoon kirjataan kaikki käyttäjän kysymykset ja tekoälyn vastaukset projektin aikana.

---

## 2026-11-23 — Projektin säännöt ja suunnittelu

### 1. Sääntöjen luominen
**Käyttäjä:** Pyysi luomaan tiukat säännöt projektille (`AGENTS.md`): ei koodin kirjoittamista, vain lukeminen ja kommentointi, lyhyet pseudokoodiesimerkit sallittu, Python-kieli, ulkoiset kirjastot sallittu, AMK 20 p harjoitustyö.
**Tekoäly:** Loi `AGENTS.md`-tiedoston ja ehdotti lisäsääntöjä (terminaalin käyttö, virheiden osoitus ilman korjauskoodia, suomen kieli, PEP 8).

### 2. Lisäsäännöt & `anto.txt`
**Käyttäjä:** Hyväksyi lisäsäännöt (koodi englanniksi, kommentit suomeksi, tiukka PEP 8) ja pyysi integroimaan `anto.txt`-vaatimukset arviointia varten.
**Tekoäly:** Päivitti `AGENTS.md`-tiedostoon yhteiset vaatimukset sekä 10 p, 15 p ja 20 p pistetasojen kriteerit.

### 3. Aloitusjärjestys ja teema
**Käyttäjä:** Kysyi mistä aloittaa ja esitteli idean Star Trek (TNG / Enterprise-D tai DS9) -teemasta, päätyen Enterprise-D:hen Patrick Stewartin muiston kunnioittamiseksi.
**Tekoäly:** Suositteli aloittamaan suunnittelusta (kartta -> esineet -> tietorakenne -> MVP) ja hahmotteli 15–16 paikan Enterprise-D-rakennetta.

### 4. Kartta, Mermaid-kaavio ja JSON-rakenne
**Käyttäjä:** Pyysi kartan hahmottelua, Mermaid-kaaviota ja mockup-JSONia. Ilmoitti myös, että pelin komennot tehdään englanniksi.
**Tekoäly:** Teki ASCII-kartan, Mermaid-vuokaavion, JSON-rakenne-esimerkin ja päivitti `AGENTS.md`:n englanninkielisille komennoille.

### 5. `data/map.json` ja `README.md`
**Käyttäjä:** Pyysi generoimaan `data/map.json`-tiedoston (opettajan luvalla datan generointiin) sekä luomaan `README.md`-merkinnän generoidusta datasta.
**Tekoäly:** Loi 16 paikan `data/map.json`-tiedoston (Deck 1, Deck 10, Deck 36) ja `README.md`-merkinnän.

### 6. Tarina, esineet ja `data/items.json`
**Käyttäjä:** Pohti tarinavaihtoehtoja (*Rascals*, yliwarp, *The Naked Now* -muunnelma) ja lukitsi *The Naked Now* -henkisen tarinan (Data selväjärkisenä pelastaa aluksen). Pyysi generoimaan `data/items.json` ja päivittämään kartan.
**Tekoäly:** Loi 8 esineen `data/items.json`-tiedoston, sijoitti esineet `data/map.json`-huoneisiin ja päivitti `README.md`:n.

### 7. Arkkitehtuuri: OOP vs. funktiot ja `models.py`
**Käyttäjä:** Valitsi OOP:n, kysyi vastuun- ja tiedostojaosta, `from_dict`-toteutuksesta, `@dataclass`:n käytöstä ja `id`-kentästä. Pyysi tarkistamaan `models.py`:n kahteen kertaan.
**Tekoäly:** Suositteli `main.py` / `models.py` / `game.py` / `storage.py` -jakoa. Selitti `@classmethod from_dict(cls, item_id, data)` -mallin ja `@dataclass`in `default_factory`-säännön. Tarkisti `models.py`:n ja huomautti `id`-nimen peittämisestä, listojen kopioinnista, `visited`-oletusarvosta, docstringeistä sekä PEP 8 -yksityiskohdista (72 merkin docstring-raja, lopun rivinvaihto).

---

## 2026-11-24 — Työkalut ja `storage.py`

### 8. `flake8`-komento
**Käyttäjä:** Pyysi `flake8`-komennon alle 72 merkin tarkistukseen.
**Tekoäly:** Antoi komennot `flake8 --max-line-length=72 --max-doc-length=72 models.py` ja `--max-line-length=79 --max-doc-length=72 .`.

### 9. `storage.py` ja alustariippumaton polku
**Käyttäjä:** Kysyi mistä jatkaa, kannattaako `storage.py` tehdä funktioilla, ja pyysi tarkistamaan `storage.py`:n sekä antamaan vinkin alustariippumattomaan `data/`-kansion lataukseen `main.py`:ssä.
**Tekoäly:** Suositteli funktioita `storage.py`:hyn. Tarkisti `storage.py`:n (huomautti `UnboundLocalError`-riskistä `JSONDecodeError`-haarassa, puuttuvasta `encoding="utf-8"`-parametrista, docstringin puutteesta ja PEP 8 -tyhjistä riveistä) ja neuvoi käyttämään `pathlib.Path(__file__).resolve().parent / "data"`.

### 10. Keskustelulokin käyttöönotto
**Käyttäjä:** Pyysi lisäämään säännön jokaisen kysymyksen ja vastauksen tallentamisesta `AI_log.md`-tiedostoon ja dumppaamaan historian sinne.
**Tekoäly:** Lisäsi säännön `AGENTS.md`-tiedostoon ja loi `AI_log.md`-lokin keskusteluhistorialla.

### 11. `resolve_data_path`-apufunktion tarkistus (`storage.py`)
**Käyttäjä:** Kertoi tehneensä `resolve_data_path`-apufunktion `storage.py`:hyn kutsuttavaksi `main.py`:stä `__file__`-parametrilla ja pyysi tarkistusta.
**Tekoäly:** Vahvisti `resolve_data_path(__file__)`-idean toimivuuden. Huomautti bugista `load_locations`-funktiossa (`except FileNotFoundError` puuttui `return {}` -> `UnboundLocalError`-riski) sekä PEP 8 -kohdista (import-järjestys standardikirjastot ennen omia moduuleja, turha tyhjä rivi docstringin jälkeen ja puuttuva rivinvaihto tiedoston lopusta).

### 12. Muistutus `AI_log.md`-päivityksestä
**Käyttäjä:** Huomautti, että `AI_log.md` unohtui päivittää edellisessä vastauksessa.
**Tekoäly:** Pahoitteli unohdusta ja lisäsi puuttuneen merkinnän sekä tämän muistutuksen lokiin.

### 13. Siirtyminen `game.py`:hyn ja `main.py`:n pituus
**Käyttäjä:** Haluaa pitää `main.py`:n alle 10 rivissä (vain main loop) ja kysyi kannattaako nyt siirtyä pelimoottoriin (`game.py`).
**Tekoäly:** Vahvisti että ohut `main.py` (`game = Game(...); game.run()`) on erinomainen rakenne. Muistutti että `storage.py`:hyn tarvitaan vielä `load_items` ja hahmotteli `Game`-luokan perusmetodit (`__init__`, `parse_command`, `handle_command`, `run`).

### 14. `storage.py` tarkistus (`load_items` ja `load_locations`)
**Käyttäjä:** Pyysi tarkistamaan `storage.py`-tiedoston mahdollisen copy-paste-virheen varalta.
**Tekoäly:** Vahvisti koodin olevan toimivaa ja PEP 8 -muotoilun olevan kunnossa yhtä puuttuvaa lopun rivinvaihtoa lukuun ottamatta. Vinkkasi mahdollisuudesta eriyttää toistuva JSON-luku apufunktioksi ja lisätä `-> Path`-tyyppivihje `resolve_data_path`-funktioon.

### 15. Muistutus `AI_log.md`-päivityksestä
**Käyttäjä:** Muistutti jälleen, että `AI_log.md`-loki jäi päivittämättä.
**Tekoäly:** Pahoitteli ja lisäsi puuttuneen merkinnän sekä tämän muistutuksen lokiin.

### 16. `models.py` tarkistus (uudelleenkatselmus)
**Käyttäjä:** Pyysi tarkistamaan `models.py`-tiedoston uudelleen ja muistutti säännöistä.
**Tekoäly:** Vahvisti että aiemmat huomiot (docstringien pituus <= 72 merkkiä, `dict(data["exits"])`-kopiointi, `Player`-docstringin `inventory`-parametri) on korjattu siististi. Huomautti enää yhdestä PEP 8 -yksityiskohdasta: tiedoston lopusta puuttuu tyhjä rivinvaihto (rivi 91).

### 17. `flake8`-tarkistus (`models.py` ja `storage.py`)
**Käyttäjä:** Pyysi ajamaan `flake8`:n tarkistaakseen, puuttuuko lopun rivinvaihto oikeasti.
**Tekoäly:** Ajoi `flake8 --max-line-length=79 --max-doc-length=72 models.py storage.py`, joka meni läpi virheettä (exit code 0). Totesti `read_file`-näkymän hämänneen ja molempien tiedostojen olevan täysin PEP 8 -puhtaita.

### 18. Pytest-testit `storage.py`-moduulille
**Käyttäjä:** Pyysi luomaan pytest-testejä stressaamaan `storage.py`-moduulia.
**Tekoäly:** Muistutti `AGENTS.md`-säännöstä (kielto luoda kooditiedostoja tai antaa valmista ratkaisukoodia). Antoi listan keskeisistä stressitestitapauksista (`load_items`, `load_locations`, `resolve_data_path`) sekä lyhyen periaate-esimerkin `pytest`in `tmp_path`-fixturen käytöstä.

### 19. `resolve_data_path`-testaus `tests/`-kansiosta
**Käyttäjä:** Kysyi, miten tiedostojen löytymistä testataan `tests/test_storage.py`-tiedostosta, koska `__file__` osoittaa `tests`-kansioon eikä projektin juureen.
**Tekoäly:** Vahvisti huomion ja esitti kaksi tapaa: 1) yksikkötestissä `tmp_path / "main.py"` -polun antaminen `resolve_data_path`-funktiolle, ja 2) oikeiden datatiedostojen testaamiseen juuripolun hakeminen esim. `storage.__file__`n kautta tai nousemalla `parent.parent`-tasolle.

### 20. Testidatan luominen (`tests/data/`)
**Käyttäjä:** Pyysi luomaan `tests/data/`-kansion, jossa on suorat kopiot oikeista `map.json`- ja `items.json`-tiedostoista sekä rikkinäiset JSON-tiedostot testausta varten.
**Tekoäly:** Loi `tests/data/map.json`, `tests/data/items.json`, `tests/data/broken_map.json` ja `tests/data/broken_items.json`.

### 21. Lisätestidatan luominen (`KeyError` ja tyyppivirhe)
**Käyttäjä:** Pyysi testidataa `KeyError`- ja `NameError`-testejä varten.
**Tekoäly:** Loi `tests/data/keyerror_map.json` (puuttuva `description`), `tests/data/keyerror_items.json` (puuttuva `name`) ja `tests/data/wrong_type_map.json` (JSON-lista sanakirjan sijaan). Selitti ettei JSON voi aiheuttaa `NameError`ia, mutta vääränmuotoinen JSON aiheuttaa `AttributeError`in tai `KeyError`in.

### 22. `KeyError`-virheenkäsittelyn sijainti (`models.py` vs. `storage.py`)
**Käyttäjä:** Kysyi, onko fiksumpi laittaa `try/except KeyError` `models.py`:hyn vai `storage.py`:hyn.
**Tekoäly:** Suositteli laittamaan `try/except`-käsittelyn `storage.py`:hyn. Selitti, että `models.py`:n kuuluu nostaa virhe, jos pakollinen kenttä puuttuu, kun taas `storage.py` vastaa tiedostojen ja datan validoinnista ja voi napata `KeyError`- sekä `AttributeError`-virheet ja käsitellä ne hallitusti.

### 23. `README.md`-merkinnän täydennys testidatasta
**Käyttäjä:** Huomautti, että `README.md` jäi päivittämättä testidatan generoinnin yhteydessä.
**Tekoäly:** Lisäsi `README.md`-tiedostoon merkinnän `tests/data/*`-testidatan generoinnista aikaleimalla.

### 24. Datan lataus `Game`-luokkaan (`storage.py` vs. `utils`)
**Käyttäjä:** Kysyi, tarvitaanko erillinen `utils`-moduuli datan lataamiseen `Game`-luokkaa (GameManager) luotaessa vai miten se kannattaa tehdä.
**Tekoäly:** Selitti, ettei `utils`-moduulia tarvita, koska `storage.py` hoitaa jo latauksen. Esitti kaksi siistiä tapaa: Tapa A (`main.py` lataa datan `storage`:lla ja antaa sen `Game(locations, items)`-oliolle — paras testattavuuden kannalta) ja Tapa B (`Game.__init__` kutsuu `storage`:a itse, jos `main.py` halutaan pitää mahdollisimman lyhyenä).

### 25. Koko projektin tarkistus (`pytest` ja `flake8`)
**Käyttäjä:** Pyysi ajamaan koko tarkistuksen ja arvioimaan koodin nykytilan.
**Tekoäly:** Ajoi `python -m pytest -v` (2/2 testiä läpi) ja `flake8 --max-line-length=79 --max-doc-length=72 .` (vain yksi F841-huomautus `main.py` rivillä 22 käyttämättömästä `game_manager`-muuttujasta). Arvioi nykytilan: tietomallit, data (16 paikkaa, 8 esinettä) ja latauslogiikka ovat kunnossa; seuraavaksi puuttuvat `GameManager`-pelilogiikka, komentotulkki, tehtävät/pisteet, `save`/`load` sekä dokumentaatio.

### 26. `rich`-kirjasto ja `requirements.txt` eri käyttöjärjestelmille
**Käyttäjä:** Kysyi, miten `requirements.txt` tulee merkitä ja asentaa `venv`-ympäristöön niin, että se toimii kaikilla käyttöjärjestelmillä.
**Tekoäly:** Neuvoi luomaan projektin juureen `requirements.txt`-tiedoston, johon kirjataan `rich` (puhdas Python-kirjasto, toimii kaikilla alustoilla; tarvittaessa kehitysriippuvuudet kuten `pytest` erikseen tai `requirements-dev.txt`). Antoi `venv`-luonti-, aktivointi- ja asennuskomennot Windowsille, Linuxille ja macOS:lle.

### 27. `rich`-kirjaston perusteet ja `ui.py`-suunnittelu
**Käyttäjä:** Pyysi opetusta `rich`-kirjaston käytöstä ja kysyi kannattaako sille tehdä oma luokka ja `ui.py`-tiedosto.
**Tekoäly:** Vahvisti, että oma `ui.py` (esim. `GameUI`-luokka) on erinomainen ratkaisu pelilogiikan ja käyttöliittymän eriyttämiseksi. Esitteli `rich`:n tärkeimmät osat tekstiseikkailuun (`Console`, `Panel`, `Table`) lyhyillä periaate-esimerkeillä.

### 28. Tyylikäs `rich`-prompti ja UI-vinkit (`ui.py`)
**Käyttäjä:** Näytti kuvakaappauksen `Observation Lounge` -paneelista ja kysyi, miten siihen saisi hienon promptikyselyn / tuen `rich`illä.
**Tekoäly:** Esitteli `rich.prompt.Prompt.ask`-luokan ja `console.input`-kehotteen käytön (esim. LCARS-henkinen kehote pisteillä). Vinkkasi myös `Panel`-komponentin `subtitle`-parametrista statusriville sekä uloskäyntien ja huoneen esineiden näyttämisestä paneelin sisällä.

### 29. `.venv`-kansion ohittaminen `flake8`:ssa
**Käyttäjä:** Kysyi, miten `.venv`-kansio jätetään pois `flake8`-tarkistuksesta.
**Tekoäly:** Antoi `--exclude=.venv`-lipun komentoriville sekä esimerkin projektin juuren `.flake8`-tiedostosta, jolla asetukset ja ohitettavat kansiot tallentuvat pysyvästi.

### 30. Terminaalin tyhjentäminen (ANSI vs. `rich`)
**Käyttäjä:** Kysyi, mikä ANSI-koodi tyhjentää terminaalin.
**Tekoäly:** Antoi ANSI-koodin `\033[2J\033[H` ja vinkkasi, että `rich.console.Console`-oliossa on valmis alustariippumaton metodi `console.clear()`, joka hoitaa tyhjennyksen siistimmin.

### 31. VS Code terminaalin Sticky Scroll -palkki
**Käyttäjä:** Näytti kuvan, jossa VS Coden terminaalin yläreunaan jää komennon "palkki" peittämään paneelin yläreunan `clear()`-kutsun jälkeen.
**Tekoäly:** Tunnisti ilmiön VS Coden terminaalin Sticky Scroll -ominaisuudeksi ja neuvoi ottamaan asetuksen `terminal.integrated.stickyScroll.enabled` pois päältä.

### 32. TUI-kirjastot (`Textual` vs. `rich`)
**Käyttäjä:** Kysyi, onko olemassa oikeaa TUI-kirjastoa, jolla komentokehotteen saisi paneelin sisään.
**Tekoäly:** Esitteli `Textual`-kirjaston (saman tekijän kuin `rich`), jossa on oikeat syötekenttä- ja paneeliwidgetit. Huomautti kuitenkin AMK-työn kontekstissa, että `Textual` on tapahtumapohjainen (`async`) ja muuttaisi pelisilmukan rakennetta, kun taas `rich` on yksinkertaisempi ja riittää täysin 20 pisteeseen.

### 33. `rich`-käyttöliittymän suunnitelma (ei koodia)
**Käyttäjä:** Pyysi suunnitelman siitä, miten TUI kannattaa rakentaa `rich`illä ilman koodiesimerkkejä.
**Tekoäly:** Esitti ylhäältä alas -ruuturakenteen (`clear()` -> statusrivi -> huonepaneeli uloskäynteineen ja esineineen -> edellisen komennon palautealue -> komentokehote), erikoisnäkymät (`Table` inventaariolle ja ohjeelle, `Panel` tutkimiselle ja voittoruudulle) sekä `GameUI`-luokan metodijaon.

### 34. ASCII-layout-kuvaus käyttöliittymästä
**Käyttäjä:** Pyysi ASCII-kuvauksen suunnitellusta layoutista.
**Tekoäly:** Piirsi ASCII-mallin ruutunäkymästä (yläpalkki, huonepaneeli uloskäynteineen ja esineineen, edellisen komennon palautealue sekä LCARS-komentokehote).

### 35. `rich.layout.Layout()`-korkeusongelma (`ui.py`)
**Käyttäjä:** Näytti kuvakaappauksen, jossa `Layout()` täyttää koko ruudun ja `LCARS:`-prompti työntää yläreunan piiloon.
**Tekoäly:** Selitti syyn (`Layout()` ottaa oletuksena 100 % terminaalin korkeudesta, joten alla oleva `Prompt.ask` rullaa näkymää yhden rivin). Suositteli käyttämään `Layout()`:n sijaan `rich.console.Group`:ia tai peräkkäisiä `Panel`-tulostuksia, jotka vievät vain tarvitsemansa rivimäärän, tai rajoittamaan `Layout`in korkeutta (`console.height - 2`).

### 36. `ui.py`:n tulostus- ja `Layout()`-ongelman selvitys
**Käyttäjä:** Kysyi, miksi `ui.py` tulostaa vain viimeisen elementin.
**Tekoäly:** Paikansi kolme syytä: 1) `Layout()` täyttää edelleen 100 % korkeudesta ja työntää edeltävän `Panel`in pois ruudulta, 2) `create_command_prompt` kutsuu `Prompt.ask`:ia jo rakennusvaiheessa ennen `clear_console()`- ja `print()`-kutsuja, ja 3) `console.print(self.elements)` tulostaa listan sellaisenaan `Group(*self.elements)`-käärinnän sijaan. Huomautti myös rivin 58–59 irtonaisesta f-stringistä (`Score`).

### 37. Koodin kokonaisarviointi ja kriittinen palaute (alkuvaihe)
**Käyttäjä:** Näytti kuvakaappauksen toimivasta `ui.py`-näkymästä ja pyysi kriittisen opettajamaisen arvion koko koodista sekä parannuskohteet.
**Tekoäly:** Ajoi `pytest` (3/3 läpi) ja `flake8` (2 käyttämätöntä importtia `ui.py`:ssä). Kehui selkeää moduulijakoa, globaalien muuttujien puuttumista ja testien mukanaoloa. Osoitti kriittiset bugit ja parannuskohdat: `main.py` rivi 22 (`SystemExit()` ei lopeta ilman `raise`a tai `return`ia), aloitushuone `"Bridge"` vs `"bridge"`, `main.py` rivi 28–30 jatkaa virheen jälkeen, `ui.py` `create_command_prompt` ei palauta syötettä, kirjoitusvirheet (`Tridocer`, `ENTERPISE`, `Kissa Errori`), import-järjestys `ui.py`:ssä sekä puuttuvat docstringit `main.py`, `game.py` ja `ui.py`-tiedostoista.

### 38. 20 pisteen suorituksen checklist
**Käyttäjä:** Pyysi checklistin nykytilanteesta ja siitä, mitä on vielä jäljellä 20 pisteen suoritukseen.
**Tekoäly:** Kokosi `anto.txt`-vaatimuksiin perustuvan checklistin valmiista ja puuttuvista osista (data & mallit valmiina; komentotulkki, pelilogiikka, tehtävät & pisteet, `save`/`load`, docstringit ja dokumentaatio vielä tekemättä).

### 39. Koodikatselmus ja `checklist.md`-tiedoston luominen
**Käyttäjä:** Pyysi ajamaan koodikatselmuksen ja tekemään yksinkertaisen `.md`-tiedoston tarkoilla otsikoilla.
**Tekoäly:** Ajoi `pytest` (3/3 läpi) ja `flake8` (3 käyttämättömään muuttujaan/importtiin liittyvää huomautusta `main.py`:ssä ja `ui.py`:ssä). Huomasi `ui.py`:n `clear_console()`-kutsun olevan `print`:n jälkeen eikä ennen sitä, sekä pienen kirjoitusvirheen (`Tricoder Data`). Loi `checklist.md`-tiedoston projektin juureen tarkoilla otsikoilla.

### 40. VS Code -laajennukset Markdown-checklistille
**Käyttäjä:** Kysyi, onko VS Codeen helppokäyttöistä laajennusta, jolla `.md`-checklistin ruutuja voi ruksia suoraan ja tiedosto päivittyisi.
**Tekoäly:** Suositteli kolmea laajennusta: `Markdown All in One` (`Alt + C` pikanäppäin tekstieditorissa), `Markdown Preview Enhanced` (hiirellä klikattavat checkboxit esikatselussa, jotka päivittävät `.md`-tiedoston) sekä `Todo Tree` koodin `# TODO`-kommenttien seurantaan.

### 41. Elementtien korkeuden mittaaminen ja promptin ankkurointi alareunaan (`rich`)
**Käyttäjä:** Kysyi, saako `rich`-elementtien korkeuden laskettua niin, että `LCARS>`-prompti tulostuu aina terminaalin viimeiselle riville.
**Tekoäly:** Selitti, että konsolin korkeus saadaan `self.console.height`-ominaisuudesta ja piirrettävien elementtien tarkka rivimäärä `len(self.console.render_lines(Group(*self.elements), self.console.options))`-kutsulla. Näiden erotuksella (`max(0, height - used_lines - 1)`) voi tulostaa sopivan määrän tyhjiä rivejä ennen `Prompt.ask`:ia.

### 42. Tilannepäivitys ja seuraavat askeleet
**Käyttäjä:** Kysyi mihin jäätiin viimeksi ja pyysi tutkimaan koodin ensin.
**Tekoäly:** Luki `ui.py`, `main.py`, `game.py` ja `checklist.md`-tiedostot sekä ajoi `pytest` (3/3 läpi) ja `flake8`. Tiivisti nykytilan: UI-korjaukset (`clear_console`-järjestys, `Tricorder Data`, `create_error_screen`) on tehty, ja seuraavaksi on vuorossa huoneen tietojen (`location.description`, `exits`, `items`) näyttäminen UI:ssa sekä komentotulkin (`parse_command`, `quit`, `look`, `go`) toteuttaminen `GameManager`iin ja kytkeminen `main.py`:n `player_input`-muuttujaan.

### 43. TNG-lyhenteen ideointi pelin nimeen
**Käyttäjä:** Kysyi, mikä sana sopisi N-kirjaimeen lyhenteessä `TNG` ("TNG - Text adventure Game").
**Tekoäly:** Ehdotti osuvia vaihtoehtoja: `Text Navigation Game`, `Text Narrative Game`, `Trek Narrative Game` ja `Textual Navigation Game`.

### 44. `ui_v2.py`:n tuplatulostuksen syy (`self.elements`)
**Käyttäjä:** Ihmetteli miksi `TNG - Text Navigation Game` -paneeli tulostuu kahdesti peräkkäin eikä tyhjenny.
**Tekoäly:** Paikansi syyn `ui_v2.py`-tiedoston `render_ui`-metodiin (rivi 74–84): `self.clear_console()` toimii kyllä oikein, mutta `self.elements`-listaa ei nollata (`self.elements = []`) ennen uuden ruudun rakentamista, jolloin `create_main_screen` lisää saman `header`-paneelin listaan joka kierroksella uudelleen.

### 45. Kuittaus tuplatulostuksen ratkaisusta
**Käyttäjä:** Kertoi miettineensä samaa muttei tajunnut sitä heti.
**Tekoäly:** Kuittasi klassiseksi bugiksi ja toivotti tsemppiä jatkamiseen.

### 46. Pelin suunniteltujen komentojen listaus
**Käyttäjä:** Kysyi, mitkä komennot peliin oli suunniteltu.
**Tekoäly:** Listasi pakolliset peruskomennot (`quit`, `look`/`examine`, `inventory`, `go` + suunnat, `take`, `drop`), 20 p tallennuskomennot (`save`, `load`) sekä lisäkomennot (`use`/`install`, `help`).

### 47. `Prompt.ask`in `choices`-parametri vs. monisanaiset komennot (`args`)
**Käyttäjä:** Kysyi, voiko `rich.prompt.Prompt`in `choices`-ominaisuutta hyödyntää monisanaisten komentojen (`args`) kanssa.
**Tekoäly:** Selitti, että `Prompt.ask(..., choices=[...])` vaatii täsmälleen listassa olevan merkkijonon, joten se hylkäisi monisanaiset komennot kuten `go north` tai `take tricorder`. Suositteli lukemaan pelikomennot ilman `choices`-parametria ja jäsentämään ne itse (`split()` -> `verb` + `args`), ja käyttämään `choices`-parametria vain valikoissa (esim. alkuvalikko `new`/`load`/`quit` tai `yes`/`no`-vahvistukset).

### 48. Pythonin sisäiset moduulit komentojen jäsentelyyn (`cmd`, `shlex`, `argparse`)
**Käyttäjä:** Kysyi, mikä Pythonin sisäinen moduuli validoi/käsittelee moniosaisia komentosyötteitä.
**Tekoäly:** Esitteli `cmd`-moduulin (`cmd.Cmd` interaktiivisille komennoille), `shlex.split()`in (lainausmerkkien käsittely) ja `argparse`n (vain käynnistysargumenteille, ei pelisilmukkaan `sys.exit()`-käyttäytymisen takia). Huomautti, että `rich`-käyttöliittymän (`ui_v2.py`) kanssa yksinkertainen `split()` + `match/dict`-reititys `GameManager`issa on silti joustavin ratkaisu.

### 49. `create_help_panel`-bugien selvitys (`ui_v2.py`)
**Käyttäjä:** Kysyi apua `ui_v2.py`-tiedoston riveihin 42–45 (`create_help_panel`).
**Tekoäly:** Paikansi kaksi bugia: 1) `cmd.values()` palauttaa `dict_values`-näkymän eikä sanakirjaa (joten `.get()` aiheuttaa `AttributeError`in; sisempi sanakirja saadaan esim. `for cmd_data in cmd.values():`-silmukalla), ja 2) `cmd_desc.append([...])` lisää listan merkkijonon sijaan, jolloin `"\n".join(cmd_desc)` aiheuttaa `TypeError`in. Vinkkasi myös yksinkertaistamaan `utils.py`:n `COMMANDS`-rakenteen suoraan sanakirjaksi tai listaksi ilman ylimääräistä avainta, sekä huomautti PEP 8 -välilyönnistä rivillä 22 (`self. commands`).

### 50. Komentojen listaus kuvauksineen (`utils.py`)
**Käyttäjä:** Pyysi listaamaan pelin komennot uudelleen.
**Tekoäly:** Listasi kaikki komennot (`quit`, `look`/`examine`, `inventory`, `go`, `take`, `drop`, `use`, `save`, `load`, `help`) lyhyine englanninkielisine kuvauksineen `utils.py`:tä varten.

### 51. `Columns`-paneelien kokoerojen syy (`ui_v2.py`)
**Käyttäjä:** Näytti kuvan kolmesta vierekkäisestä paneelista (`Commands`, `Room info`, `Commands`), joista keskimmäinen (`Room info`) on kapeampi ja matalampi, ja kysyi mistä se johtuu.
**Tekoäly:** Selitti, että `rich`in `Panel` on oletuksena sisältönsä kokoinen, ja `Columns(panels, expand=True)` mitoittaa sarakkeet sisällön leveyden ja korkeuden mukaan. Neuvoi käyttämään `equal=True`-parametria (`Columns(..., equal=True, expand=True)`) tai `Table.grid(expand=True)` + `ratio`-sarakkeita tasaleveyteen, ja `height`-parametria tasakorkeuteen.

### 52. `Table.grid` paneelien asetteluun (`ui_v2.py`)
**Käyttäjä:** Kysyi miten `Table`a käytetään ja saako sillä täysin samankokoisia paneeleita.
**Tekoäly:** Selitti `Table.grid(expand=True)`-rakenteen ja `add_column(ratio=...)`-suhteiden käytön leveyden jakamiseen, sekä huomautti että tasakorkeus vaatii silti `Panel`-olioille saman `height`-parametrin. Antoi lyhyen periaate-esimerkin.

### 53. `Table.grid`in `ratio=1`-ongelman selvitys (`ui_v2.py`)
**Käyttäjä:** Ihmetteli, miksei `ratio=1` tehnyt paneeleista samankokoisia.
**Tekoäly:** Paikansi syyt `ui_v2.py`-tiedostosta: 1) `create_table_layout`-metodia (jossa `add_column(ratio=1)` on) ei kutsuta missään, joten `self.grid` käytti oletussarakkeita sisällön mukaan; 2) `self.grid` luodaan `__init__`issä eikä nollaudu kierrosten välillä, jolloin `add_row` lisää joka kierroksella uuden rivin; ja 3) korkeus vaatii erikseen `height`-parametrin `Panel`-olioihin.

### 54. `help`-komennon rooli pelissä
**Käyttäjä:** Kysyi mitä `help`-komennon pitikään tehdä.
**Tekoäly:** Selitti vaihtoehdot: koska pääruudussa on jo `Commands`-paneeli, `help` voi joko näyttää tarkemman ohjeen/pelivihjeen (mitä tehdä seuraavaksi ja esimerkkejä), avata erillisen ohjetaulukon, tai vaihtoehtoisesti `Commands`-paneelin voi piilottaa oletusruudusta ja näyttää sen vain `help`-komennolla.

### 55. Sarakkeiden järjestyksen pitäminen vakiona `Table.grid`issä (`ui_v2.py`)
**Käyttäjä:** Kysyi miten paneelien järjestyksen saa pysymään samana, kun `inv_panel` tai `help_panel` on `False`.
**Tekoäly:** Neuvoi antamaan `grid.add_row(...)`:lle aina saman määrän alkioita (3 saraketta) laittamalla piilotettujen paneelien paikalle tyhjän merkkijonon `""` (esim. `help_panel` tai `""` vasemmalle, `room_panel` keskelle, `inv_panel` tai `""` oikealle), jolloin paneelien sijainti ei hypi.

### 56. Unicode-emojien lisääminen esinedataan (`items.json`)
**Käyttäjä:** Pyysi keksimään hyvät Unicode-emojit kaikille esineille ja syöttämään ne suoraan dataan.
**Tekoäly:** Lisäsi `"icon"`-kentän ja osuvat Unicode-emojit (`💾`, `🔧`, `💎`, `☕`, `🩺`, `📡`, `📋`, `⚡`) tiedostoihin `data/items.json` ja `tests/data/items.json`, sekä päivitti merkinnän `README.md`:hen.

### 57. Monirivinen tyylitelty teksti `Panel`in sisällä (`ui_v2.py`)
**Käyttäjä:** Kysyi miten monirivisen tyylitellyn tekstin saa toimimaan `ui_v2.py`-tiedoston riveillä 72–85 (`create_inventory_panel`).
**Tekoäly:** Selitti ettei `Panel` osaa renderöidä Python-listaa (`inv`) suoraan, vaan listan voi kääriä `Group(*inv)`-olioksi (joka sinulla on jo importattuna) tai rakentaa yhden `Text()`-olion `text.append(..., style=...)`-kutsuilla. Muistutti myös käyttämään `self.create_panel(..., height=...)`-apumetodia, jotta korkeus pysyy samana muiden paneelien kanssa.

### 58. `rich`-tekstiefektit huonepaneeliin (`ui_v2.py`)
**Käyttäjä:** Kysyi, onko `rich`issä hienoja tekstiefektejä tylsähkön huonetekstin elävöittämiseen.
**Tekoäly:** Esitteli `rich`in parhaat teksti- ja asetteluefektit: `[reverse]`-tyyli LCARS-otsikkopalkkeihin, `[italic]`/`[dim]`-korostukset, `rich.rule.Rule` vaakaviivoihin/väliotsikoihin, avainsanojen (suunnat, esineet ikoneineen) värikorostus sekä `Group`:lla eri osien yhdistäminen paneelin sisään.

### 59. Useampi ehto `match/case`-haarassa (`|`)
**Käyttäjä:** Kysyi saako `match/case`-rakenteeseen kaksi ehtoa samaan `case`-haaraan.
**Tekoäly:** Vahvisti, että Pythonissa käytetään pystyviivaa `|` (`case "look" | "examine":`), ei `or`-avainsanaa, ja mainitsi myös `if`-vartijan (`case "go" if target:`).

### 60. Esineiden lyhenteet (`aliases`) `items.json`-tiedostoon
**Käyttäjä:** Kysyi fiksua ratkaisua pitkien esinenimien kirjoittamiseen (`take`, `look`, `drop`) ja pyysi keksimään lyhenteet sekä lisäämään ne `items.json`-tiedostoon.
**Tekoäly:** Lisäsi `"aliases"`-listan jokaiseen esineeseen tiedostoissa `data/items.json` ja `tests/data/items.json` (esim. `chip`, `spanner`, `crystal`, `tea`/`earl`, `med`, `tri`, `padd`, `phaser`) sekä päivitti `README.md`:n. Vinkkasi myös lisäämään `aliases`-kentän `Item`-luokkaan (`models.py`).

### 61. 3-kirjaimiset esinekoodit (`code`) `items.json`-tiedostoon
**Käyttäjä:** Tarkensi tarkoittaneensa 3-kirjaimisia koodeja (kuten `EGT` Earl Grey Tealle) ja pyysi lisäämään ne erikseen.
**Tekoäly:** Lisäsi jokaiselle esineelle `"code"`-kentän (esim. `ISC`, `HDS`, `DLC`, `EGT`, `MTR`, `TRC`, `PAD`, `PHS`) sekä vastaavan pienikirjaimisen koodin `aliases`-listaan tiedostoissa `data/items.json` ja `tests/data/items.json`, ja päivitti `README.md`:n.

### 62. Terminaalin merkkikoon (205 × 25) pikseliresoluutio
**Käyttäjä:** Kysyi, montako pikseliä on 205 × 25 kokoinen terminaali ruudun resoluutiossa.
**Tekoäly:** Selitti, että pikselikoko riippuu fontista; tyypillisellä VS Coden fontilla (merkki n. 8–9 × 18–20 px) 205 × 25 merkkiä vastaa noin 1650–1850 px leveyttä ja 450–500 px korkeutta.

### 63. Terminaalin minimikokovaatimuksen (`205 × 25`) riski eri näytöillä
**Käyttäjä:** Kertoi asettaneensa `205 × 25` minimikoon ehdoksi, koska se mahtuu 1920 × 1080 -resoluutiolle.
**Tekoäly:** Varoitti, että opettajan tai kannettavan (esim. 13" MacBookin skaalattu resoluutio tai oletuskokoinen terminaali-ikkuna) leveys on usein 80–160 merkkiä, jolloin `205` merkin minimivaatimus lukitsisi pelin `terminal_size_err`-ruutuun. Suositteli turvallisemmaksi minimirajaksi esim. `100–120` saraketta.

### 64. Tiivis `Commands`-paneeli ja `help <command>` -tuki
**Käyttäjä:** Totesi `Commands`-paneelin olevan liian leveä pitkien kuvausten takia ja mietti ratkaisua kuvausten näyttämiseen.
**Tekoäly:** Suositteli pitämään pääruudun `Commands`-paneelissa vain lyhyet komennot (esim. `go <dir>`, `take <item>`), ja lisäämään `help <command>` -toiminnon, joka näyttää juuri kysytyn komennon pitkän kuvauksen `COMMANDS`-sanakirjasta.

### 65. Joka toisen rivin väritys pseudokoodina (`ui_v2.py`)
**Käyttäjä:** Pyysi pseudokoodia siihen, miten `create_help_panel`-metodissa (rivit 101–103) saa joka toisen rivin värjättyä.
**Tekoäly:** Antoi lyhyen pseudokoodiesimerkin `enumerate`-silmukan ja jakojäännöksen (`idx % 2 == 0`) käytöstä värin valintaan. Huomautti myös samassa näkymässä näkyneestä pienestä bugista `create_room_panel`:n rivillä 87–88 (`len(loc.items) % 2` vs `len(items) == 2` ja `add_row(*items)`).

### 66. Git-historian ja seurattujen tiedostojen tarkistus
**Käyttäjä:** Kysyi, ettei gitiin mennyt salaisuuksia tai turhaa dataa.
**Tekoäly:** Tarkisti `git status`, `git ls-files` ja `git log -n 5 --stat`. Vahvisti ettei salaisuuksia (`.env`, avaimia) eikä raskaita kansioita (`.venv`, `__pycache__`, `.pytest_cache`) ole päätynyt gitiin. Huomautti vain kahdesta pienestä siivouskohteesta: vanha `ui.py.old` ja editorikohtainen `.vscode/settings.json`.

### 67. Väripalettisuositukset `rich`-käyttöliittymään (`ui_v2.py`)
**Käyttäjä:** Näytti kuvan valmiista 3-paneelisesta käyttöliittymästä ja pyysi parempia värikoodeja (`green`/`blue`-vuorottelun tilalle).
**Tekoäly:** Suositteli luopumaan perus-`"blue"`-väristä (liian tumma Windows PowerShellissä) ja ehdotti kahta palettia: 1) Star Trek LCARS -paletti (`gold1` / `orange1` / `medium_purple1` / `sky_blue1`), ja 2) korkeakontrastinen vuorottelu (`bright_cyan` ja `white` tai `grey82`), sekä vinkkasi korostamaan reunuksia esim. `orange1`- ja `cyan`-väreillä.


---

## 2026-11-29 — Tallennus ja lataus (`save` / `load`)

### 68. `load`-komennon `AttributeError: 'list' object has no attribute 'get'` -bugin selvitys
**Käyttäjä:** Ajoi `load`-komennon ja sai jäljityksen `AttributeError: 'list' object has no attribute 'get'` (`game.py:29`), kun `self.locations` muuttui listaksi. Kysyi mikä muuttaa sen listaksi.
**Tekoäly:** Paikansi syyn `storage.py`:hyn ja `game.py`:hyn: 1) `save_game` tallentaa sijainnit listana sanakirjoja sanakirjan sijaan; 2) `load_game` kutsuu `load_locations(__file__, locations_data)` antaen `filepath`-parametriksi oman Python-tiedostonsa (`storage.py`); 3) `load_locations` yrittää ensin jäsentää `filepath`-tiedoston JSONina (`load_data_from_file`), mikä epäonnistuu (`success = False`), ylikirjoittaa sitten `raw_json`-muuttujan `data`-listalla ja palaa heti `if not success:`-haarasta takaisin muuntamatta listaa `Location`-sanakirjaksi (eikä `raw_json.items()` muutenkaan toimisi listalla); 4) `load_game` jättää `s`-lipun huomiotta ja palauttaa listan `game.py`:lle. Osoitti samalla piilevät jatko-ongelmat (`Player.from_dict` jättää inventaarion merkkijonoiksi `Item`-olioiden sijaan, `score` puuttuu `to_dict`:stä ja `selected_item` `from_dict`:stä, `load_game`:n `None`-paluuarvo virhetilanteessa kaataisi purun) sekä PEP 8 -rikkomukset (`flake8`: `E741` muuttujanimi `l`, `E302`, `E301`, `W292`, `W391` ja puuttuvat docstringit).
