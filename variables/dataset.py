import numpy as np

from variables.bag3d import BAG3D_CATEGORICAL_FEATURES, BAG3D_NUMERIC_FEATURES
from variables.facades import FACADE_COLUMNS

TARGET_COLUMN = "Temperatuuroverschrijding"

ENERGY_LABEL_NUMERIC_FEATURES = ["Bouwjaar"]
BAG_NUMERIC_FEATURES = [
    "VboOppervlakte",
    "VboX",
    "VboY",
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
    *FACADE_COLUMNS,
]
NUMERIC_FEATURES = ENERGY_LABEL_NUMERIC_FEATURES + BAG_NUMERIC_FEATURES + BAG3D_NUMERIC_FEATURES
CATEGORICAL_FEATURES = ["Gebouwtype", "Gebouwsubtype", "Energieklasse", "PostcodeRegion", *BAG3D_CATEGORICAL_FEATURES]
ALL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

CSV_SEPARATOR = ";"
CSV_DECIMAL = ","
CSV_METADATA_LINE_COUNT = 2
CSV_CHUNK_SIZE = 500_000
RESIDENTIAL_BUILDING_CLASS = "W"

COLUMNS_TO_READ = [
    "Registratiedatum",
    "BAGVerblijfsobjectID",
    "Postcode",
    "Gebouwklasse",
    "Berekeningstype",
    TARGET_COLUMN,
    "Bouwjaar",
    "Gebouwtype",
    "Gebouwsubtype",
    "Energieklasse",
]

VALID_RANGES = {
    TARGET_COLUMN: (0, 30),
    "Bouwjaar": (1500, 2030),
    "VboOppervlakte": (10, 2000),
}

LEGAL_TOJULI_LIMIT = 1.2
RISK_CLASS_BOUNDARIES = [-np.inf, LEGAL_TOJULI_LIMIT, np.inf]
RISK_CLASS_LABELS = ["laag", "hoog"]
HIGH_RISK_LABEL = "hoog"
CLASS_SCORE_METRICS = ["precision", "recall"]
CLASS_SCORE_COLUMNS = [f"{metric}_{label}" for label in RISK_CLASS_LABELS for metric in CLASS_SCORE_METRICS]
