PAND_ID_PREFIX = "NL.IMBAG.Pand."
SQL_CHUNK_SIZE = 1_000_000
SLOPED_ROOF_MIN_DEGREES = 5

PAND_ATTRIBUTE_COLUMNS = {
    "b3_dak_type": "Pand3dDakType",
    "b3_bouwlagen": "Pand3dBouwlagen",
    "b3_h_maaiveld": "Pand3dMaaiveld",
    "b3_opp_buitenmuur": "Pand3dBuitenmuurOppervlakte",
    "b3_opp_scheidingsmuur": "Pand3dScheidingsmuurOppervlakte",
    "b3_opp_dak_plat": "Pand3dDakPlatOppervlakte",
    "b3_opp_dak_schuin": "Pand3dDakSchuinOppervlakte",
    "b3_volume_lod22": "Pand3dVolume",
    "b3_kwaliteitsindicator": "Pand3dKwaliteitsindicator",
}

GPKG_ENVELOPE_BYTES = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}
GPKG_HEADER_BYTES = 8

BAG3D_NUMERIC_FEATURES = [
    "Pand3dBouwlagen",
    "Pand3dHoogte",
    "Pand3dBuitenmuurOppervlakte",
    "Pand3dScheidingsmuurOppervlakte",
    "Pand3dScheidingsmuurAandeel",
    "Pand3dDakPlatAandeel",
    "Pand3dVolume",
    "Pand3dKwaliteitsindicator",
    "Pand3dDakZuidAandeel",
    "Pand3dDakHelling",
    "Pand3dBuitenmuurPerWoning",
]
BAG3D_CATEGORICAL_FEATURES = ["Pand3dDakType"]
