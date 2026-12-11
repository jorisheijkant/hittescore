# Hittescore
Deze code is geschreven in het kader van een AI-cursus van het [Fonds Bijzondere Journalistieke Projecten](https://fondsbjp.nl/). 

Met deze repo maken we een model aan dat aan de hand van een aantal variabelen probeert om de hittescore van een gebouw of woning te voorspellen. 

## Modellen trainen

```bash
pip install -r requirements.txt
python join_datasets.py                     # EP-online + BAG koppelen (eenmalig)
python join_datasets.py --refresh-cache     # CSV en BAG-archieven opnieuw inlezen
python train_models.py                      # 500.000 woningen (standaard)
python train_models.py --sample 0           # alle woningen met een TOjuli-waarde
python train_models.py --only clf_hist_gradient_boosting
```

`join_datasets.py` leest de woninglabels uit `data/energielabels.csv` en de verblijfsobjecten (VBO) en panden (PND) uit `data/lvbag-extract-nl/`. De BAG-XML (samen ongeveer 80 GB uitgepakt) wordt parallel over alle CPU-kernen gelezen, rechtstreeks uit de zip-bestanden. Elke bron krijgt een cache in `data/` (`energy_labels_residential.pkl`, `bag_verblijfsobjecten.pkl`, `bag_panden.pkl`), en het resultaat komt in `data/ep_bag_dwellings.pkl`. Die dataset bevat woningen mét én zonder TOjuli: `train_models.py` traint op de eerste groep, de tweede is de groep waarvoor we willen voorspellen. Instellingen zoals paden, sample-grootte en random seed staan als constanten bovenin beide scripts.

Per model komt er een `models/<naam>.joblib` (preprocessing + model in één sklearn-pipeline), plus een scorekaart in `models/scorecard.md` en `models/scorecard.csv`. Laad een model met `joblib.load(...)` en roep `.predict(...)` aan op een DataFrame met de featurekolommen uit `variables/dataset.py`.
## Data

- **Target:** `Temperatuuroverschrijding` (TOjuli) uit de EP-online energielabels. Alleen NTA 8800-labels hebben deze waarde (ongeveer 59% van de rijen).
- **Opschonen:** alleen woningen (`Gebouwklasse = W`), per verblijfsobject het meest recente label, en alleen labels die met een BAG-verblijfsobject te koppelen zijn. Bij het trainen worden waarden buiten de bereiken in `variables/dataset.py` weggefilterd. Een TOjuli boven 30 geldt als placeholder of fout (bijvoorbeeld 450); het 99e percentiel ligt rond 7.
- **Koppeling:** label → verblijfsobject via `BAGVerblijfsobjectID`, verblijfsobject → pand via de eerste `PandRef`. Uit de BAG-historie wordt per object alleen het actuele voorkomen gebruikt (zonder `eindGeldigheid` en `eindRegistratie`).
- **Uitgangspunt features:** het model is bedoeld voor woningen die nog geen TOjuli hebben (oudere labels). Daarom alleen kenmerken die daar ook beschikbaar zijn. Gebruiksoppervlakte, compactheid en NTA-uitkomsten als `Energiebehoefte` staan alleen op NTA 8800-labels en zitten er dus niet in.
- **Features uit het energielabel:** bouwjaar, gebouwtype, -subtype, energieklasse en de eerste twee cijfers van de postcode (`PostcodeRegion`). Let op: de energieklasse van oudere labels is met een andere methode berekend dan die van NTA 8800-labels.
- **Features uit de BAG-verblijfsobjecten:** oppervlakte, RD-coördinaten (`VboX`, `VboY`), aantal gebruiksdoelen, en het aandeel van de woning in de totale oppervlakte van het pand.
- **Features uit de BAG-panden:** oorspronkelijk bouwjaar en de footprint, met grondoppervlakte, omtrek, vormfactor (omtrek / √oppervlakte) en lengte-breedteverhouding. Ook de richting van de lengteas, als sin/cos van 2× de hoek, zodat 0° en 180° gelijk zijn. Die richting zegt iets over welke kant de gevels op liggen, en dus over zoninstraling.
- **Afgeleid per pand:** aantal woningen en verblijfsobjecten (zonder ingetrokken of niet-gerealiseerde objecten) en een geschat aantal bouwlagen (totale VBO-oppervlakte / grondoppervlakte).
- **Gevels per windrichting** (`functions/facades/`, cache `data/bag_gevels.pkl`): zoninstraling via de gevels is een van de grootste factoren in TOjuli. Daarom wordt per pand berekend hoeveel meter gevel vrij ligt naar het noorden, oosten, zuiden en westen, en welk deel van de omtrek tegen een buurpand aan ligt. Een gevel geldt als gedeeld als er binnen 0,3 m een ander pand staat over minstens 1 m lengte; zo tellen hoekjes niet mee. Gesloopte, niet-gerealiseerde en nog niet gebouwde panden tellen niet als buur. De richting is die van de buitenwaartse normaal van elke gevelzijde, ingedeeld in vier kwadranten van 90°. Binnenplaatsen (gaten in de footprint) worden niet meegeteld. Bij appartementen gaat het om het hele gebouw: welke gevels bij een specifieke woning horen, staat niet in de BAG.
- **3D BAG** (`functions/bag3d/`, bron `data/3dbag_nl.gpkg`, cache `data/3dbag_panden.pkl`): [3D BAG](https://3dbag.nl) versie 2025.09.03 van TU Delft en 3DGI, licentie CC BY 4.0 (vermelding: "© 3DBAG by tudelft3d and 3DGI"). Download `https://data.3dbag.nl/v20250903/3dbag_nl.gpkg.zip` (19,6 GB) en pak uit in `data/` (111,6 GB). De GeoPackage wordt read-only met `sqlite3` gelezen, zonder GDAL. Gekoppeld op pand-ID, na het weghalen van het voorvoegsel `NL.IMBAG.Pand.`. Features:
  - uit de laag `pand`: daktype, oppervlakte buitenmuur en scheidingsmuur (plus het aandeel scheidingsmuur), aandeel plat dak, volume, geschat aantal bouwlagen (alleen tot 5, ongeveer 40% gevuld) en de kwaliteitsindicator;
  - uit `lod12_2d`: gebouwhoogte boven maaiveld, als de hoogste 70e-percentiel dakhoogte van de pand-delen min de maaiveldhoogte (beide in m NAP);
  - uit `lod22_2d`: per pand het aandeel dakoppervlak dat hellend is (≥ 5°) en op het zuiden ligt, en de gemiddelde dakhelling, beide gewogen naar het geprojecteerde oppervlak van de dakvlakken;
  - afgeleid: buitenmuuroppervlakte per woning in het pand.
  Ongeveer 400.000 BAG-panden hebben geen 3D-model; die krijgen lege waarden.

## Modellen

Er worden twee modellen getraind (`functions/models/build_model_catalog.py`). Eerder zijn ook baselines, lineaire regressie, ridge, decision tree, KNN, KMeans-clustering, logistische regressie en gradient boosting-regressie geprobeerd; die scoorden allemaal slechter en zijn verwijderd.

- **`random_forest`** (regressie) voorspelt de TOjuli-waarde zelf. Dit was het beste regressiemodel (MAE 0,72, R² 0,40 op de volledige dataset), maar het traagste om te trainen en het grootste bestand.
- **`clf_hist_gradient_boosting`** (classificatie) voorspelt een risicoklasse: *laag* (TOjuli ≤ 1,2, voldoet aan de wettelijke grens voor nieuwbouw) en *hoog* (> 1,2). De grenzen en namen staan in `RISK_CLASS_BOUNDARIES` en `RISK_CLASS_LABELS` in `variables/dataset.py`; na een wijziging moet het model opnieuw getraind worden.

## Scorekaart

- **MAE / RMSE:** gemiddelde fout in TOjuli-eenheden (lager is beter); RMSE straft grote fouten zwaarder.
- **R²:** het deel van de variatie dat het model verklaart (1 is perfect, 0 is niet beter dan het gemiddelde).
- **class_accuracy / class_macro_F1:** hoe goed de risicoklasse klopt. Voor het regressiemodel worden de voorspellingen eerst in klassen ingedeeld. Macro-F1 weegt elke klasse even zwaar, dus een model dat alleen de grootste klasse voorspelt scoort laag.
- **precision_<klasse> / recall_<klasse>:** recall is het deel van de woningen in die klasse dat het model herkent; precision is het deel van de voorspellingen voor die klasse dat klopt. Kijk vooral naar `recall_hoog`: hoeveel woningen boven de wettelijke grens worden gevonden.
- **fit_seconds / predict_seconds:** trainingstijd en voorspeltijd.

## Voorspellen

```bash
conda run -n train-models python predict_tojuli.py
```

Past het model uit de constante `MODEL_NAME` bovenin `predict_tojuli.py` toe op alle woningen in `data/ep_bag_dwellings.pkl` en schrijft het resultaat naar `data/tojuli_voorspellingen.csv`. Draai dit in dezelfde omgeving als `train_models.py`, want joblib-modellen laden alleen goed met dezelfde scikit-learn-versie.

- Per woning: ID's, postcode, RD-coördinaten (`VboX`, `VboY`), berekeningstype, de belangrijkste features volgens de permutation importance (zie `KEY_FEATURE_COLUMNS` in `variables/predicting.py`), de TOjuli van het label (`TOjuliLabel`, als die er is en geldig is) en de voorspelling. Ook woningen mét een label krijgen een voorspelling, zodat je die kunt vergelijken.
- Met een classifier: `RisicoklasseVoorspeld`, de kans op die klasse (`RisicoklasseKans`) en de kans per klasse (`KansLaag`, `KansHoog`). Een woning wordt *hoog* zodra `KansHoog` minstens `HIGH_RISK_THRESHOLD` is (constante bovenin `predict_tojuli.py`); anders wint de klasse met de hoogste kans. Een lagere drempel vindt meer woningen boven de grens, maar geeft ook meer vals alarm. Bij twee klassen is 0,5 hetzelfde als gewoon de meest waarschijnlijke klasse kiezen. Het gemiddelde van `KansHoog` over een buurt is een betere schatting van het aandeel woningen met hoog risico dan het tellen van voorspelde klassen.
- Met een regressor: `TOjuliVoorspeld` en de daarvan afgeleide risicoklasse.
- `Risicoklasse` is de uiteindelijke klasse: van het label als dat er is (`TOjuliBron = energielabel`), anders van het model (`TOjuliBron = model`).
- Woningen zonder energielabel zitten niet in de dataset en krijgen dus geen voorspelling.

## Feature importance

Voor beide modellen berekent `train_models.py` de permutation importance. Dat gebeurt op 50.000 testrijen met 3 herhalingen (`variables/explaining.py`). Per feature worden de waarden door elkaar geschud, waarna gemeten wordt hoeveel slechter het model wordt: bij regressie de stijging in MAE, bij classificatie de daling in macro-F1. Een waarde rond 0, of iets negatief, betekent dat het model de feature niet gebruikt.

Behalve per feature gebeurt dit ook per databron (energielabel, locatie, BAG, gevels, 3D BAG), waarbij alle features van een bron tegelijk en met dezelfde volgorde geschud worden. Dat is nodig omdat features binnen een bron vaak dezelfde informatie bevatten: schud je alleen `VboX`, dan vangen `VboY` en `PostcodeRegion` dat op en lijkt locatie onterecht onbelangrijk. De uitkomst staat in `models/feature_importance.md` en `models/feature_importance.csv`.
