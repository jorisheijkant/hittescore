from variables.bag3d import BAG3D_CATEGORICAL_FEATURES, BAG3D_NUMERIC_FEATURES
from variables.facades import FACADE_COLUMNS

IMPORTANCE_SAMPLE_SIZE = 50_000
IMPORTANCE_REPEATS = 3
IMPORTANCE_RANDOM_STATE = 42

FEATURE_SOURCES = {
    "Energielabel": ["Bouwjaar", "Gebouwtype", "Gebouwsubtype", "Energieklasse"],
    "Locatie": ["VboX", "VboY", "PostcodeRegion"],
    "BAG": [
        "VboOppervlakte",
        "VboAantalGebruiksdoelen",
        "VboAandeelVanPand",
        "PandBouwjaar",
        "PandGrondoppervlakte",
        "PandOmtrek",
        "PandVormfactor",
        "PandLengteBreedteVerhouding",
        "PandLengteasSin",
        "PandLengteasCos",
        "PandAantalWoningen",
        "PandAantalVerblijfsobjecten",
        "PandGeschatteBouwlagen",
    ],
    "Gevels": FACADE_COLUMNS,
    "3D BAG": BAG3D_NUMERIC_FEATURES + BAG3D_CATEGORICAL_FEATURES,
}
