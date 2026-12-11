IDENTIFYING_COLUMNS = [
    "BAGVerblijfsobjectID",
    "BAGPandID",
    "Postcode",
    "VboX",
    "VboY",
    "Berekeningstype",
]

KEY_FEATURE_COLUMNS = [
    "Gebouwtype",
    "Gebouwsubtype",
    "Bouwjaar",
    "PandBouwjaar",
    "Energieklasse",
    "VboOppervlakte",
    "PandGrondoppervlakte",
    "PandVormfactor",
    "PandAantalWoningen",
    "PandGevelGedeeldAandeel",
    "Pand3dHoogte",
    "Pand3dVolume",
    "Pand3dBuitenmuurOppervlakte",
    "Pand3dScheidingsmuurAandeel",
    "Pand3dDakHelling",
]

OUTPUT_COLUMNS = IDENTIFYING_COLUMNS + KEY_FEATURE_COLUMNS
