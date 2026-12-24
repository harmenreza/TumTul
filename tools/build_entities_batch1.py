#!/usr/bin/env python3
"""Generate data/entities/*.json for batch 1 from compact weight tables.

Notation inside W(): feature -> {value: (weight, note_id, [sources])}
A bare integer weight means "no note, inherit entity default sources".
Run: python3 tools/build_entities_batch1.py
"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "entities"
OUT.mkdir(parents=True, exist_ok=True)

def W(default_sources, table):
    fw = {}
    for feat, vals in table.items():
        fw[feat] = {}
        for val, spec in vals.items():
            if isinstance(spec, int):
                fw[feat][val] = {"weight": spec, "source_ids": default_sources}
            else:
                w, note, src = spec
                d = {"weight": w, "source_ids": src or default_sources}
                if note:
                    d["note_id"] = note
                fw[feat][val] = d
    return fw

ENTITIES = []

def E(**kw):
    ENTITIES.append(kw)

# ---------------------------------------------------------------- age × physis (features 1.1.0)
# The 10–19 decade is split into three age_group values. By default all three inherit the
# weight written for "10-19" in the tables below. PHYSIS_OVERRIDES gives explicit
# (open, closed) weights + note for entities whose likelihood depends on physeal status.
PHYSIS_OVERRIDES = {
    "giant_cell_tumour_of_bone": (-5, 2, "Hampir selalu terjadi setelah fisis menutup", ["S-01", "S-16"]),
    "chondroblastoma":           (3, 1, "Khas pada fisis terbuka; masih dapat dijumpai segera setelah fisis menutup", ["S-01", "S-06"]),
    "simple_bone_cyst":          (3, 1, "Lesi pada masa sebelum maturitas skeletal; menjadi laten setelah maturitas skeletal tercapai", ["S-01", "S-06"]),
    "non_ossifying_fibroma":     (3, 2, "Mulai mengalami osifikasi setelah pubertas", ["S-01", "S-06"]),
    "aneurysmal_bone_cyst":      (3, 2, None, ["S-01", "S-06"]),
    "osteochondroma":            (3, 2, "Pertumbuhan berhenti saat maturitas skeletal tercapai", ["S-01", "S-04"]),
    "ewing_sarcoma":             (3, 2, None, ["S-01", "S-04"]),
    "langerhans_cell_histiocytosis": (2, 1, None, ["S-01", "S-23"]),
    "osteomyelitis":             (2, 1, "Osteomyelitis hematogen di metafisis khas sebelum maturitas skeletal", ["S-01"]),
    "clear_cell_chondrosarcoma": (-5, -2, "Lesi epifisis pada dewasa; tidak dijumpai pada fisis terbuka", ["S-01", "S-18"]),
    "chondromyxoid_fibroma":     (3, 2, None, ["S-01", "S-06"]),
    "osteosarcoma_telangiectatic": (3, 3, None, ["S-01", "S-15"]),
    "intraosseous_ganglion_geode": (-2, -2, "Intraosseous ganglion dapat dijumpai pada remaja; geode degeneratif khas pada dewasa", ["S-01"]),
}

# features 1.2.0 — explicit weights for the three values added after validation v1
CONTINUITY_OVERRIDES = {   # transverse: juxtacortical_continuous
    "osteochondroma": (3, "Kontinuitas korteks dan medula dengan tulang induk merupakan ciri khas", ["S-01", "S-26"]),
    "osteosarcoma_parosteal": (-5, "Massa melekat pada korteks tanpa kontinuitas medula", ["S-01", "S-15"]),
    "bpop_nora_lesion": (-5, "Tidak terdapat kontinuitas korteks dan medula (berbeda dengan osteochondroma)", ["S-01", "S-25"]),
    "periosteal_chondroma": (-5, None, ["S-01", "S-25"]),
    "osteosarcoma_periosteal": (-5, None, ["S-01", "S-15"]),
}
SAUCERIZATION_OVERRIDES = {  # cortex: saucerization
    "periosteal_chondroma": (3, "Cekungan korteks dengan tepi sklerotik atau buttress merupakan ciri khas", ["S-01", "S-25"]),
    "osteosarcoma_periosteal": (2, "Erosi permukaan korteks dengan penebalan korteks di bawah massa", ["S-01", "S-15"]),
    "osteosarcoma_parosteal": (0, None, ["S-01"]),
    "bpop_nora_lesion": (0, None, ["S-01"]),
    "osteochondroma": (-2, "Osteochondroma tidak mengerosi korteks tulang induk", ["S-01"]),
}

# features 1.3.0 / schema 1.1.0 — prevalence prior (0 common, -1 rare, -2 very rare), S-01, S-05, S-06
BASE_PRIOR = {
    "desmoplastic_fibroma": -2, "clear_cell_chondrosarcoma": -2, "adamantinoma_ofd_spectrum": -2,
    "bpop_nora_lesion": -2, "periosteal_chondroma": -2, "osteosarcoma_parosteal": -2, "osteosarcoma_periosteal": -2,
    "osteosarcoma_telangiectatic": -1, "chordoma": -1, "chondromyxoid_fibroma": -1, "primary_bone_lymphoma": -1,
    "osteoblastoma": -1, "chondroblastoma": -1, "brown_tumour": -1, "intraosseous_lipoma": -1, "paget_disease": -1,
}
BASE_PRIOR_NOTE = {-2: "Entitas sangat jarang: prior prevalensi −2", -1: "Entitas jarang: prior prevalensi −1"}
# matrix: coarse_trabeculae (features 1.3.0)
TRABECULAE_OVERRIDES = {
    "vertebral_haemangioma": (3, "Trabekula vertikal kasar merupakan ciri khas", ["S-01", "S-19"]),
    "paget_disease": (1, "Trabekula kasar dan menebal pada fase campuran atau sklerotik", ["S-01"]),
    "bone_metastasis": (-2, None, ["S-01"]), "plasmacytoma_myeloma": (-2, None, ["S-01", "S-24"]),
}

def finalize(e):
    """Expand age_group['10-19'] into _open/_closed/_unknown, drop legacy 'physis', and derive
    weights for the three feature values added in features 1.2.0 (continuity, saucerization,
    periosteal present_unspecified) where no explicit override exists."""
    fw = e["feature_weights"]
    src1 = e["source_ids"][:1]
    bp = BASE_PRIOR.get(e["id"], 0)
    e["base_prior"] = bp
    e["base_prior_source_ids"] = ["S-01", "S-05", "S-06"]
    if bp: e["base_prior_note_id"] = BASE_PRIOR_NOTE[bp]
    if e["id"] in TRABECULAE_OVERRIDES:
        w, note, src = TRABECULAE_OVERRIDES[e["id"]]
        fw.setdefault("matrix", {})["coarse_trabeculae"] = {"weight": w, "source_ids": src, **({"note_id": note} if note else {})}
    # transverse: juxtacortical_continuous — default: same as juxtacortical_surface
    tr = fw.setdefault("transverse", {})
    if e["id"] in CONTINUITY_OVERRIDES:
        w, note, src = CONTINUITY_OVERRIDES[e["id"]]
        tr["juxtacortical_continuous"] = {"weight": w, "source_ids": src, **({"note_id": note} if note else {})}
    elif "juxtacortical_surface" in tr:
        tr["juxtacortical_continuous"] = dict(tr["juxtacortical_surface"])
    # cortex: saucerization — default 0 (unwritten) unless override
    if e["id"] in SAUCERIZATION_OVERRIDES:
        w, note, src = SAUCERIZATION_OVERRIDES[e["id"]]
        fw.setdefault("cortex", {})["saucerization"] = {"weight": w, "source_ids": src, **({"note_id": note} if note else {})}
    # periosteal: present_unspecified — +1 if the entity rewards any periosteal pattern, -2 if it strongly expects none
    pe = fw.setdefault("periosteal", {})
    if "present_unspecified" not in pe:
        active = max([pe.get(k, {}).get("weight", 0) for k in ("solid_thin", "shell", "lamellated", "spiculated", "codman")] + [0])
        none_w = pe.get("none", {}).get("weight", 0)
        if active >= 1:
            pe["present_unspecified"] = {"weight": 1, "source_ids": src1, "note_id": "Reaksi periosteal menandakan proses aktif; polanya tidak dapat ditentukan"}
        elif none_w >= 2:
            pe["present_unspecified"] = {"weight": -2, "source_ids": src1, "note_id": "Reaksi periosteal tidak lazim pada entitas ini"}
    fw.pop("physis", None)
    ag = fw.setdefault("age_group", {})
    base = ag.pop("10-19", None)
    if base is None:
        base = {"weight": 0, "source_ids": e["source_ids"][:1]}
    ag["10-19_unknown"] = dict(base)
    ov = PHYSIS_OVERRIDES.get(e["id"])
    if ov:
        w_open, w_closed, note, src = ov
        ag["10-19_open"] = {"weight": w_open, "source_ids": src, **({"note_id": note} if note else {})}
        ag["10-19_closed"] = {"weight": w_closed, "source_ids": src, **({"note_id": note} if note else {})}
    else:
        ag["10-19_open"] = dict(base)
        ag["10-19_closed"] = dict(base)
    return e

# ---------------------------------------------------------------- osteogenic
E(id="osteosarcoma_conventional", name_en="Conventional (high-grade central) osteosarcoma",
  name_id="Osteosarkoma konvensional", aliases=["osteosarcoma", "OS"],
  who_group="osteogenic", behaviour="malignant",
  definition_id="Sarkoma tulang primer tersering, ditandai oleh produksi osteoid oleh sel tumor; puncak insiden pada remaja, dengan lokasi tersering di metafisis tulang panjang sekitar lutut dan humerus proksimal.",
  source_ids=["S-01", "S-15", "S-04", "S-05"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": 1, "10-19": (3, "Puncak insiden pada remaja usia 15–19 tahun", ["S-01", "S-05"]), "20-39": 1, "40-59": 0,
                  "60+": (1, "Puncak kedua: osteosarcoma sekunder pada Paget disease atau pascaradiasi", ["S-01"])},
    "bone_class": {"long_bone": 2, "flat_bone": 1, "spine_body": 0, "small_tubular_hand_foot": -2},
    "longitudinal": {"metaphysis": (3, "Lokasi klasik di metafisis, dekat fisis dengan pertumbuhan cepat", None), "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 2, "central": 1, "cortical": -2, "juxtacortical_surface": (-2, "Osteosarcoma permukaan dinilai sebagai entitas terpisah (parosteal atau periosteal osteosarcoma)", None)},
    "density": {"lytic": 1, "mixed": 2, "sclerotic": 1},
    "margin_lodwick": {"IA": -5, "IB": -2, "IC": 2, "II": 2, "III": 2},
    "cortex": {"intact": -2, "endosteal_scalloping": -2, "expansion_shell": -2, "focal_breach": 1, "destruction": 2},
    "soft_tissue_mass": {"present": 2, "absent": -2},
    "periosteal": {"none": -2, "solid_thin": -2, "shell": -5, "lamellated": 2, "spiculated": (3, "Pola sunburst dengan densitas yang meningkat akibat matriks osteoid", ["S-01", "S-15"]), "codman": (3, "Segitiga Codman merupakan gambaran klasik osteosarcoma", None)},
    "matrix": {"osteoid": (3, "Matriks osteoid (fluffy atau cloud-like) merupakan ciri khas", None), "none": 0, "chondroid": 0, "ground_glass": -5},
  }),
  pitfalls_id=["Osteomyelitis yang agresif dapat menyerupai pola reaksi periosteal dan destruksi pada osteosarcoma.", "Telangiectatic osteosarcoma tampak litik ekspansil dan dapat menyerupai ABC.", "Matriks yang tidak tampak tidak menyingkirkan osteosarcoma."])

E(id="osteoid_osteoma", name_en="Osteoid osteoma", name_id="Osteoid osteoma", aliases=["OO"],
  who_group="osteogenic", behaviour="benign",
  definition_id="Tumor pembentuk tulang jinak berukuran kecil (<2 cm) dengan nidus lusen yang dikelilingi sklerosis reaktif; gejala khas berupa nyeri malam yang membaik dengan NSAID.",
  source_ids=["S-01", "S-06"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 2, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": 3, "spine_posterior": 2, "flat_bone": 0, "small_tubular_hand_foot": 1},
    "longitudinal": {"diaphysis": 3, "metaphysis": 1, "epiphysis_apophysis": 0},
    "transverse": {"cortical": (3, "Lesi yang berpusat di korteks dengan penebalan korteks berbentuk fusiform", None), "juxtacortical_surface": 1, "central": 0, "eccentric": 0},
    "density": {"sclerotic": 3, "mixed": 1, "lytic": 0},
    "margin_lodwick": {"IA": 1, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 1, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"solid_thin": (3, "Reaksi periosteal solid yang teratur atau penebalan korteks fokal", None), "none": 0, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"osteoid": 1, "none": 1, "chondroid": -5, "ground_glass": -5},
    "size_cm": {"<2": 3, "2-5": -2, ">5": -5},
    "clinical_flags": {"night_pain_nsaid_relief": 3},
  }),
  pitfalls_id=["Sklerosis padat dapat menutupi nidus pada radiograf; CT scan irisan tipis dapat memperlihatkan nidus.", "Stress fracture dan abses Brodie dapat memberi gambaran serupa."])

E(id="osteoblastoma", name_en="Osteoblastoma", name_id="Osteoblastoma",
  who_group="osteogenic", behaviour="intermediate_locally_aggressive",
  definition_id="Tumor pembentuk tulang yang jinak tetapi agresif lokal; secara histologis mirip osteoid osteoma, tetapi berukuran lebih besar (>2 cm) dan cenderung terus tumbuh; predileksi pada elemen posterior vertebra.",
  source_ids=["S-01", "S-06", "S-20"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 2, "40-59": -2, "60+": -5},
    "bone_class": {"spine_posterior": (3, "Predileksi pada elemen posterior vertebra", ["S-20"]), "sacrum": 1, "long_bone": 1, "flat_bone": 0},
    "longitudinal": {"diaphysis": 1, "metaphysis": 1},
    "transverse": {"cortical": 1, "central": 1, "eccentric": 1},
    "density": {"mixed": 2, "lytic": 1, "sclerotic": 1},
    "margin_lodwick": {"IA": 2, "IB": 1, "IC": 0, "II": -5, "III": -5},
    "cortex": {"expansion_shell": 2, "intact": 1, "destruction": -2},
    "soft_tissue_mass": {"present": 0},
    "periosteal": {"solid_thin": 1, "none": 1, "codman": -2, "spiculated": -2},
    "matrix": {"osteoid": 2, "none": 1, "chondroid": -5, "ground_glass": -2},
    "size_cm": {"<2": (-2, "Ukuran <2 cm lebih mengarah ke osteoid osteoma", None), "2-5": 2, ">5": 1},
  }),
  pitfalls_id=["Dapat disertai komponen ABC sekunder.", "Edema sumsum tulang dan jaringan lunak yang luas pada MRI dapat menyerupai proses agresif (S-20)."])

# ---------------------------------------------------------------- chondrogenic
E(id="osteochondroma", name_en="Osteochondroma", name_id="Osteokondroma", aliases=["exostosis"],
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tonjolan tulang bertudung kartilago (cartilage cap) di permukaan metafisis, dengan korteks dan rongga medula yang berkesinambungan dengan tulang induk; tumor tulang jinak tersering pada anak.",
  source_ids=["S-01", "S-04", "S-26"],
  feature_weights=W(["S-01", "S-04"], {
    "age_group": {"0-9": 2, "10-19": 3, "20-39": (2, "Sering ditemukan secara insidental pada dewasa muda", None), "40-59": 0, "60+": -2},
    "bone_class": {"long_bone": 3, "flat_bone": 1, "spine_posterior": 1, "small_tubular_hand_foot": 0},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": -2, "epiphysis_apophysis": -5},
    "transverse": {"juxtacortical_surface": (3, "Lesi permukaan dengan kontinuitas korteks dan medula terhadap tulang induk", None), "central": -5, "eccentric": -5, "cortical": -5},
    "density": {"sclerotic": (2, "Tonjolan tulang matur dengan densitas setara tulang induk", None), "mixed": 1, "lytic": -5},
    "cortex": {"intact": 1, "destruction": -5},
    "soft_tissue_mass": {"absent": 1, "present": (-2, "Massa jaringan lunak atau cartilage cap yang tebal pada dewasa: curigai transformasi menjadi chondrosarcoma sekunder", ["S-26"])},
    "periosteal": {"none": 2, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"chondroid": 1, "none": 1, "osteoid": 0, "ground_glass": -5},
    "multiplicity": {"multiple": (1, "Multipel: hereditary multiple exostoses; risiko transformasi ganas lebih tinggi", ["S-26"])},
  }),
  pitfalls_id=["Pertumbuhan lesi atau nyeri yang baru timbul setelah maturitas skeletal mengharuskan penilaian ketebalan cartilage cap dengan MRI (S-26).", "BPOP (lesi Nora) dan parosteal osteosarcoma tidak memiliki kontinuitas medula dengan tulang induk."])

E(id="enchondroma", name_en="Enchondroma", name_id="Enkondroma",
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan hialin jinak intrameduler; sangat sering dijumpai di tulang tubular tangan, sedangkan di tulang panjang biasanya merupakan temuan insidental dengan matriks kondroid.",
  source_ids=["S-01", "S-06", "S-18"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 0, "10-19": 1, "20-39": 2, "40-59": 2, "60+": 1},
    "bone_class": {"small_tubular_hand_foot": (3, "Lokasi tersering; chondrosarcoma jarang dijumpai di tangan dan kaki", None), "long_bone": 1, "flat_bone": (-2, "Di pelvis, lesi kondroid lebih sering merupakan chondrosarcoma", None), "spine_body": -2},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"central": 2, "eccentric": 0, "cortical": -2, "juxtacortical_surface": (-2, "Chondroma di permukaan tulang dinilai sebagai periosteal chondroma", None)},
    "density": {"lytic": 1, "mixed": 2, "sclerotic": 0},
    "margin_lodwick": {"IA": 1, "IB": 2, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": 2, "endosteal_scalloping": (1, "Endosteal scalloping dangkal lazim dijumpai; kedalaman >2/3 tebal korteks mengarah ke chondrosarcoma", ["S-18"]), "expansion_shell": (1, "Ekspansi lazim dijumpai hanya di tulang tubular kecil", None), "focal_breach": -2, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 2, "solid_thin": -2, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"chondroid": 3, "none": 1, "osteoid": -5, "ground_glass": -2},
    "size_cm": {"<2": 1, "2-5": 0, ">5": (-2, "Ukuran >5 cm meningkatkan kecurigaan terhadap chondrosarcoma", ["S-18"])},
    "multiplicity": {"multiple": (1, "Multipel: enchondromatosis (penyakit Ollier atau sindrom Maffucci)", ["S-01"])},
  }),
  pitfalls_id=["Enchondroma dan atypical cartilaginous tumour pada tulang panjang sering tidak dapat dibedakan hanya dari radiograf; nyeri, ukuran, endosteal scalloping yang dalam, dan pertumbuhan lesi merupakan faktor penentu (S-18).", "Kalsifikasi pada medullary bone infarct dapat menyerupai matriks kondroid."])

E(id="chondroblastoma", name_en="Chondroblastoma", name_id="Kondroblastoma",
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan jinak yang hampir selalu terletak di epifisis atau apofisis pada pasien dengan fisis yang masih terbuka atau baru menutup.",
  source_ids=["S-01", "S-06"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": (0, "Sebagian besar kasus pada usia 10–25 tahun", None), "40-59": -5, "60+": -5},
    "bone_class": {"long_bone": 3, "flat_bone": 0, "calcaneus": 1, "patella": 1},
    "longitudinal": {"epiphysis_apophysis": (3, "Lesi epifisis atau apofisis sebelum maturitas skeletal merupakan ciri khas", None), "metaphysis": 0, "diaphysis": -5},
    "transverse": {"eccentric": 2, "central": 1, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": -5},
    "margin_lodwick": {"IA": 3, "IB": 1, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": 1, "expansion_shell": 0, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 1, "solid_thin": 1, "lamellated": (1, "Reaksi periosteal lamelar kadang dijumpai meskipun lesi jinak", None), "spiculated": -5, "codman": -5},
    "matrix": {"chondroid": 2, "none": 1, "osteoid": -2, "ground_glass": -5},
    "size_cm": {"<2": 1, "2-5": 1, ">5": -2},
  }),
  pitfalls_id=["Edema sumsum tulang yang luas pada MRI dapat menimbulkan kesan agresif.", "Pada dewasa dengan fisis tertutup, GCTB dan clear cell chondrosarcoma menjadi diagnosis banding lesi epifisis."])

E(id="chondrosarcoma_central", name_en="Central chondrosarcoma (incl. atypical cartilaginous tumour / grade 1)",
  name_id="Kondrosarkoma sentral (termasuk atypical cartilaginous tumour / derajat 1)", aliases=["ACT", "chondrosarcoma", "CS"],
  who_group="chondrogenic", behaviour="malignant",
  definition_id="Tumor tulang rawan ganas intrameduler pada dewasa paruh baya; WHO 2020 menamai lesi derajat 1 di skeletal apendikular sebagai atypical cartilaginous tumour dan lesi di skeletal aksial sebagai chondrosarcoma derajat 1.",
  source_ids=["S-01", "S-18", "S-05", "S-13"],
  feature_weights=W(["S-01", "S-18"], {
    "age_group": {"0-9": -5, "10-19": -2, "20-39": 1, "40-59": (3, "Puncak insiden 30–60 tahun", ["S-01", "S-05"]), "60+": 2},
    "bone_class": {"flat_bone": (3, "Pelvis: lesi kondroid di lokasi ini jauh lebih sering ganas", None), "long_bone": 2, "spine_body": 1, "sacrum": 1, "small_tubular_hand_foot": -2},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": -2, "juxtacortical_surface": -2},
    "density": {"lytic": 1, "mixed": 2, "sclerotic": -2},
    "margin_lodwick": {"IA": -2, "IB": 1, "IC": 3, "II": 1, "III": 1},
    "cortex": {"intact": -2, "endosteal_scalloping": (2, "Endosteal scalloping yang dalam merupakan tanda penting chondrosarcoma derajat rendah", None), "expansion_shell": 1, "focal_breach": 2, "destruction": 2},
    "soft_tissue_mass": {"present": 2, "absent": 0},
    "periosteal": {"none": 0, "solid_thin": 0, "lamellated": 1, "spiculated": 0, "codman": 0},
    "matrix": {"chondroid": 3, "none": 1, "osteoid": -5, "ground_glass": -5},
    "size_cm": {"<2": -2, "2-5": 0, ">5": 2},
  }),
  pitfalls_id=["Chondrosarcoma derajat rendah dapat tampak geografik dengan korteks utuh (margin IB); hal ini merupakan pengecualian penting dari kaidah 'margin tegas berarti jinak'.", "Dediferensiasi: komponen litik agresif yang berdampingan dengan matriks kondroid."])

# ---------------------------------------------------------------- osteoclastic giant cell rich
E(id="giant_cell_tumour_of_bone", name_en="Giant cell tumour of bone", name_id="Tumor sel raksasa tulang", aliases=["GCTB", "GCT"],
  who_group="osteoclastic_giant_cell_rich", behaviour="intermediate_locally_aggressive",
  definition_id="Tumor agresif lokal pada dewasa muda setelah fisis menutup; tampak sebagai lesi litik eksentrik di meta-epifisis yang meluas hingga tulang subkondral, tanpa matriks; digolongkan sebagai tumor intermediate oleh WHO 2020.",
  source_ids=["S-01", "S-16", "S-13"],
  feature_weights=W(["S-01", "S-16"], {
    "age_group": {"0-9": -5, "10-19": 1, "20-39": (3, "Puncak insiden pada usia 20–40 tahun", None), "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (3, "Femur distal, tibia proksimal, radius distal: >80% kasus", None), "sacrum": 1, "spine_body": 1, "flat_bone": 0, "small_tubular_hand_foot": 0},
    "longitudinal": {"epiphysis_apophysis": (3, "Meluas hingga tulang subkondral", None), "metaphysis": 1, "metadiaphysis": 0, "diaphysis": -2},
    "transverse": {"eccentric": 3, "central": 0, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": (-2, "Komponen sklerotik tidak khas; dapat dijumpai akibat pembentukan tulang reaktif, pascafraktur, atau pascaterapi denosumab", None), "sclerotic": -5},
    "margin_lodwick": {"IA": (0, "Tepi sklerotik tidak khas untuk GCTB, tetapi tepi sklerotik tipis dapat dijumpai pada lesi laten", ["S-01", "S-16"]), "IB": 3, "IC": (1, "GCTB agresif dapat menunjukkan zona transisi lebar", None), "II": -2, "III": -2},
    "cortex": {"intact": 0, "endosteal_scalloping": 1, "expansion_shell": 2, "focal_breach": 1, "destruction": 0},
    "soft_tissue_mass": {"present": 0},
    "periosteal": {"none": 1, "shell": 2, "solid_thin": 0, "lamellated": -2, "spiculated": -2, "codman": -2},
    "matrix": {"none": 2, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Sering disertai komponen ABC sekunder.", "Sebelum maturitas skeletal, chondroblastoma merupakan diagnosis banding utama lesi epifisis.", "Transformasi ganas jarang; metastasis paru yang secara histologis jinak dapat terjadi."])

E(id="aneurysmal_bone_cyst", name_en="Aneurysmal bone cyst", name_id="Kista tulang aneurismal", aliases=["ABC"],
  who_group="osteoclastic_giant_cell_rich", behaviour="benign",
  definition_id="Lesi kistik multilokuler berisi darah yang ekspansil dan eksentrik, umumnya dijumpai pada dua dekade pertama; dapat bersifat primer atau sekunder terhadap lesi lain.",
  source_ids=["S-01", "S-06", "S-20"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 2, "10-19": 3, "20-39": 1, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": 2, "spine_posterior": (3, "Predileksi pada elemen posterior vertebra", ["S-20"]), "flat_bone": 1, "sacrum": 1},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 3, "central": 1, "cortical": 0, "juxtacortical_surface": 0},
    "density": {"lytic": 3, "mixed": -2, "sclerotic": -5},
    "margin_lodwick": {"IA": 1, "IB": 2, "IC": (0, "Dapat tampak agresif karena ekspansi yang cepat", None), "II": -2, "III": -2},
    "cortex": {"intact": 0, "expansion_shell": (3, "Ekspansi menyerupai balon (ballooning) dengan cangkang tipis", None), "focal_breach": 0, "destruction": -2},
    "soft_tissue_mass": {"present": -2},
    "periosteal": {"shell": 3, "none": 1, "solid_thin": 0, "lamellated": -2, "spiculated": -2, "codman": -2},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Telangiectatic osteosarcoma merupakan diagnosis banding terpenting karena gambarannya serupa: cari matriks dan komponen padat.", "ABC sekunder dapat menyertai GCTB, osteoblastoma, dan chondroblastoma."])

E(id="non_ossifying_fibroma", name_en="Non-ossifying fibroma / fibrous cortical defect", name_id="Fibroma non-osifikasi / defek kortikal fibrosa", aliases=["NOF", "fibroxanthoma", "FCD"],
  who_group="osteoclastic_giant_cell_rich", behaviour="benign",
  definition_id="Lesi fibrosa jinak yang berpusat di korteks metafisis tulang panjang pada anak dan remaja; memiliki tepi sklerotik, mengalami osifikasi, dan menghilang setelah pubertas. Disebut fibrous cortical defect bila berukuran <2 cm.",
  source_ids=["S-01", "S-06", "S-04"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 3, "10-19": 3, "20-39": (0, "Pada dewasa muda biasanya sudah sklerotik atau dalam fase penyembuhan", None), "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": (3, "Paling sering di femur distal dan tibia", None), "flat_bone": -5, "spine_body": -5, "spine_posterior": -5, "small_tubular_hand_foot": -5},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 3, "diaphysis": 0, "epiphysis_apophysis": -5},
    "transverse": {"eccentric": 3, "cortical": 3, "central": -2, "juxtacortical_surface": -2},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": (1, "Fase penyembuhan: sklerotik homogen", None)},
    "margin_lodwick": {"IA": (3, "Tepi sklerotik bergelombang (scalloped) merupakan ciri khas", None), "IB": (1, "Tepi sklerotik kadang tidak dideskripsikan pada lesi besar", None), "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 1, "endosteal_scalloping": 1, "expansion_shell": 1, "focal_breach": -2, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 2, "solid_thin": 0, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 2, "ground_glass": 0, "osteoid": -2, "chondroid": -2},
  }),
  pitfalls_id=["Tergolong 'don't touch lesion' klasik: biopsi tidak diperlukan bila gambarannya tipikal.", "Fraktur patologis dapat terjadi pada lesi berukuran besar."])

# ---------------------------------------------------------------- other mesenchymal
E(id="simple_bone_cyst", name_en="Simple (unicameral) bone cyst", name_id="Kista tulang simpel (unikameral)", aliases=["UBC", "SBC"],
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Rongga berisi cairan serosa yang terletak sentral di metafisis tulang panjang pada anak, terutama humerus dan femur proksimal; sering baru ditemukan setelah terjadi fraktur patologis.",
  source_ids=["S-01", "S-06", "S-04"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 3, "10-19": 3, "20-39": 0, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": (3, "Humerus proksimal dan femur proksimal", None), "calcaneus": 3, "flat_bone": -2, "spine_body": -5, "spine_posterior": -5},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": (1, "Bergeser ke arah diafisis seiring pertumbuhan tulang", None), "epiphysis_apophysis": -5},
    "transverse": {"central": 3, "eccentric": -2, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": -2, "sclerotic": -5},
    "margin_lodwick": {"IA": 2, "IB": 2, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 1, "expansion_shell": (2, "Penipisan korteks simetris tanpa ekspansi yang melebihi lebar fisis", None), "focal_breach": (0, "Fraktur patologis dengan fallen fragment sign mendukung simple bone cyst", None), "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 2, "solid_thin": (0, "Hanya bila terdapat fraktur patologis", None), "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["ABC lebih eksentrik dan ekspansil; simple bone cyst terletak sentral dan lebarnya tidak melebihi lebar fisis.", "Intraosseous lipoma dengan kalsifikasi sentral merupakan diagnosis banding di kalkaneus."])

E(id="fibrous_dysplasia", name_en="Fibrous dysplasia", name_id="Displasia fibrosa", aliases=["FD"],
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Lesi fibro-oseus jinak akibat mutasi GNAS; tulang normal digantikan oleh jaringan fibrosa dengan trabekula imatur; matriks ground-glass merupakan gambaran klasik; dapat monostotik atau poliostotik.",
  source_ids=["S-01", "S-22"],
  feature_weights=W(["S-01", "S-22"], {
    "age_group": {"0-9": 2, "10-19": 3, "20-39": 2, "40-59": 0, "60+": -2},
    "bone_class": {"long_bone": (2, "Femur proksimal (deformitas shepherd's crook)", None), "craniofacial": 3, "flat_bone": 1, "spine_body": 0},
    "longitudinal": {"diaphysis": 2, "metadiaphysis": 2, "metaphysis": 2, "epiphysis_apophysis": -2},
    "transverse": {"central": 3, "eccentric": 0, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"mixed": 3, "lytic": 1, "sclerotic": 1},
    "margin_lodwick": {"IA": 3, "IB": 1, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 1, "endosteal_scalloping": 1, "expansion_shell": 2, "focal_breach": -2, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -2, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"ground_glass": (3, "Matriks ground-glass merupakan ciri khas, meskipun tidak selalu tampak", None), "none": 1, "chondroid": (0, "Fokus fibrokartilago dapat menimbulkan kalsifikasi berpola kondroid", None), "osteoid": -2},
    "multiplicity": {"multiple": (1, "Poliostotik: pertimbangkan sindrom McCune–Albright atau sindrom Mazabraud", None)},
  }),
  pitfalls_id=["Lesi tanpa matriks ground-glass dapat menyerupai kista atau NOF.", "Transformasi ganas sangat jarang; nyeri yang baru timbul atau destruksi korteks memerlukan evaluasi lebih lanjut."])

# ---------------------------------------------------------------- vascular
E(id="vertebral_haemangioma", name_en="Vertebral haemangioma", name_id="Hemangioma vertebra",
  who_group="vascular", behaviour="benign",
  definition_id="Lesi vaskular jinak tersering di korpus vertebra pada dewasa; penebalan trabekula vertikal memberi pola corduroy pada radiograf dan pola polka-dot pada CT scan potongan aksial.",
  source_ids=["S-01", "S-19"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": -2, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"spine_body": 3, "craniofacial": (1, "Haemangioma kalvaria: pola sunburst (radier)", ["S-19"]), "long_bone": -2, "flat_bone": 0},
    "longitudinal": {"not_applicable": 0},
    "transverse": {"central": 2},
    "density": {"mixed": (2, "Trabekula vertikal yang menebal di antara area lusen", None), "sclerotic": 1, "lytic": 1},
    "margin_lodwick": {"IA": 1, "IB": 1, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 2, "focal_breach": -2, "destruction": -5},
    "soft_tissue_mass": {"present": (-2, "Varian agresif dengan komponen epidural atau paraspinal jarang dijumpai", None)},
    "periosteal": {"none": 3},
    "matrix": {"none": 2, "osteoid": -2, "chondroid": -5, "ground_glass": -2},
    "multiplicity": {"multiple": 1},
  }),
  pitfalls_id=["Haemangioma atipikal (miskin lemak) pada MRI dapat menyerupai metastasis; CT scan memperlihatkan trabekula vertikal.", "Metastasis dan plasma cell myeloma merupakan diagnosis banding utama lesi korpus vertebra pada kelompok usia ini."])

# ---------------------------------------------------------------- notochordal
E(id="chordoma", name_en="Chordoma", name_id="Kordoma",
  who_group="notochordal", behaviour="malignant",
  definition_id="Tumor ganas yang tumbuh lambat dan berasal dari sisa notokorda, terletak di garis tengah skeletal aksial, tersering di sakrokoksigeal dan klivus; tampak sebagai lesi litik destruktif dengan massa jaringan lunak yang besar.",
  source_ids=["S-01", "S-05"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -5, "10-19": -5, "20-39": 1, "40-59": 3, "60+": 3},
    "bone_class": {"sacrum": (3, "Sakrokoksigeal merupakan lokasi tersering", None), "spine_body": 2, "craniofacial": (1, "Klivus", None), "long_bone": -5, "flat_bone": -5, "spine_posterior": -2},
    "longitudinal": {"not_applicable": 0},
    "transverse": {"central": 2},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IB": 1, "IC": 2, "II": 1, "III": 0, "IA": -2},
    "cortex": {"destruction": 2, "focal_breach": 1, "intact": -2},
    "soft_tissue_mass": {"present": (3, "Massa presakral besar, sering tidak sebanding dengan luas destruksi tulang", None), "absent": -2},
    "periosteal": {"none": 1},
    "matrix": {"none": 2, "chondroid": (0, "Kalsifikasi amorf dapat dijumpai; bedakan dari chondrosarcoma", None), "osteoid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Chondrosarcoma dan GCTB di sakrum merupakan diagnosis banding utama.", "Insiden chordoma meningkat dalam data registri (S-05), kemungkinan karena peningkatan deteksi."])

# ---------------------------------------------------------------- haematopoietic
E(id="plasmacytoma_myeloma", name_en="Plasma cell myeloma / solitary plasmacytoma of bone", name_id="Mieloma sel plasma / plasmasitoma soliter tulang", aliases=["myeloma", "MM"],
  who_group="haematopoietic", behaviour="malignant",
  definition_id="Neoplasma sel plasma pada usia lanjut yang mengenai sumsum merah; tampak sebagai lesi litik punched-out multipel tanpa sklerosis reaktif, atau sebagai lesi ekspansil soliter (solitary plasmacytoma of bone).",
  source_ids=["S-01", "S-24"],
  feature_weights=W(["S-01", "S-24"], {
    "age_group": {"0-9": -5, "10-19": -5, "20-39": -2, "40-59": 2, "60+": 3},
    "bone_class": {"spine_body": 3, "flat_bone": 3, "craniofacial": 2, "long_bone": (1, "Bagian proksimal tulang panjang (sumsum merah)", None), "small_tubular_hand_foot": -2},
    "longitudinal": {"diaphysis": 1, "metaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"central": 2, "eccentric": 0},
    "density": {"lytic": 3, "mixed": -2, "sclerotic": (-2, "Sklerotik hanya pada varian yang jarang (sindrom POEMS)", None)},
    "margin_lodwick": {"IB": (3, "Punched-out: berbatas tegas tanpa tepi sklerotik", None), "IC": 1, "II": 1, "III": 1, "IA": -2},
    "cortex": {"endosteal_scalloping": 2, "destruction": 1, "expansion_shell": (1, "Plasmacytoma dapat tampak ekspansil dengan gambaran mini-brain", None), "intact": 0},
    "soft_tissue_mass": {"present": 1},
    "periosteal": {"none": 2, "solid_thin": -2, "lamellated": -2, "spiculated": -2, "codman": -2},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": 3},
  }),
  pitfalls_id=["Lesi baru tampak pada radiograf setelah 30–50% massa tulang hilang; skeletal survey yang negatif tidak menyingkirkan diagnosis (S-01, S-24).", "Osteoporosis difus dapat menjadi satu-satunya tanda radiografis."])

E(id="langerhans_cell_histiocytosis", name_en="Langerhans cell histiocytosis (eosinophilic granuloma)", name_id="Histiositosis sel Langerhans (granuloma eosinofilik)", aliases=["LCH", "EG"],
  who_group="haematopoietic", behaviour="intermediate_locally_aggressive",
  definition_id="Proliferasi klonal sel histiosit Langerhans pada anak; tampak sebagai lesi litik dengan gambaran bervariasi, dari berbatas tegas hingga agresif, dengan predileksi pada kalvaria, diafisis tulang panjang, dan korpus vertebra (vertebra plana).",
  source_ids=["S-01", "S-23", "S-21"],
  feature_weights=W(["S-01", "S-23"], {
    "age_group": {"0-9": 3, "10-19": 2, "20-39": 0, "40-59": -2, "60+": -5},
    "bone_class": {"craniofacial": (3, "Lesi litik soliter di kalvaria dengan tepi miring (bevelled edge)", None), "long_bone": 2, "spine_body": (2, "Vertebra plana", None), "flat_bone": 2, "clavicle": (1, "Entitas tersering di klavikula dalam satu seri 113 kasus", ["S-21"])},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 1, "metaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"central": 2, "eccentric": 0, "cortical": 0},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": (-2, "Sklerosis hanya pada fase penyembuhan", None)},
    "margin_lodwick": {"IB": 2, "IA": (1, "Tepi sklerotik tampak pada fase penyembuhan", None), "IC": 2, "II": (1, "Dapat tampak agresif dan menyerupai Ewing sarcoma atau osteomyelitis", None), "III": 0},
    "cortex": {"endosteal_scalloping": (1, "Endosteal scalloping memberi gambaran budding appearance di tulang panjang", ["S-23"]), "focal_breach": 1, "destruction": 1, "expansion_shell": 1, "intact": 0},
    "soft_tissue_mass": {"present": 1},
    "periosteal": {"lamellated": 2, "solid_thin": 1, "none": 1, "spiculated": -2, "codman": -2},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": (1, "Multifokal pada sekitar 20% kasus", ["S-01"])},
  }),
  pitfalls_id=["Dikenal sebagai 'great mimicker': diagnosis banding pada anak meliputi Ewing sarcoma, osteomyelitis, dan lymphoma.", "Pola keterlibatan skeletal pada anak menyerupai plasma cell myeloma pada dewasa (S-23)."])

# ---------------------------------------------------------------- small round cell
E(id="ewing_sarcoma", name_en="Ewing sarcoma", name_id="Sarkoma Ewing",
  who_group="undifferentiated_small_round_cell", behaviour="malignant",
  definition_id="Sarkoma sel bulat kecil (small round cell sarcoma) dengan fusi gen kelompok FET–ETS; pada anak mengenai diafisis tulang panjang, sedangkan pada dewasa muda lebih sering mengenai tulang pipih; tampak sebagai lesi permeatif dengan massa jaringan lunak besar dan reaksi periosteal lamelar.",
  source_ids=["S-01", "S-04", "S-05", "S-13"],
  feature_weights=W(["S-01", "S-04"], {
    "age_group": {"0-9": 3, "10-19": 3, "20-39": 1, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": 2, "flat_bone": (2, "Pelvis dan iga, terutama pada pasien berusia >20 tahun", None), "spine_body": 1, "sacrum": 1, "clavicle": 1},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 2, "metaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"central": 2, "eccentric": 0, "cortical": -2, "juxtacortical_surface": -2},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": 0},
    "margin_lodwick": {"IA": -5, "IB": -2, "IC": 1, "II": 3, "III": 3},
    "cortex": {"intact": (1, "Pertumbuhan permeatif melalui kanalis Havers dapat menyebabkan korteks tampak relatif utuh", None), "focal_breach": 2, "destruction": 1, "endosteal_scalloping": -2, "expansion_shell": -5},
    "soft_tissue_mass": {"present": 3, "absent": -2},
    "periosteal": {"lamellated": (3, "Pola onion-skin yang klasik", None), "spiculated": (2, "Pola hair-on-end", None), "codman": 1, "solid_thin": -2, "none": -2, "shell": -5},
    "matrix": {"none": 1, "osteoid": -2, "chondroid": -5, "ground_glass": -5},
  }),
  rules=[
    {"id": "ewing_soft_tissue_without_destruction", "when": {"soft_tissue_mass": ["present"], "cortex": ["intact", "focal_breach"]}, "weight": 2,
     "note_id": "Massa jaringan lunak besar tanpa destruksi korteks yang nyata: pola tumor sel bulat kecil (small round cell tumour)", "source_ids": ["S-01"]},
    {"id": "ewing_adult_flat_bone", "when": {"age_group": ["20-39"], "bone_class": ["flat_bone"]}, "weight": 1,
     "note_id": "Pada dewasa muda, Ewing sarcoma lebih sering mengenai tulang pipih", "source_ids": ["S-01"]},
  ],
  pitfalls_id=["Osteomyelitis dan LCH merupakan diagnosis banding tersering pada anak karena gambarannya serupa.", "Primary lymphoma of bone menunjukkan pola permeatif yang serupa pada dewasa."])

# ---------------------------------------------------------------- non-neoplastic / secondary
E(id="bone_metastasis", name_en="Bone metastasis (carcinoma)", name_id="Metastasis tulang (karsinoma)",
  who_group="non_neoplastic_or_secondary", behaviour="secondary_malignant",
  definition_id="Keganasan tulang tersering pada dewasa berusia >40 tahun; mengikuti distribusi sumsum merah (skeletal aksial, pelvis, bagian proksimal tulang panjang), poliostotik pada >90% kasus, dan dapat bersifat litik, sklerotik, atau campuran.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": (-2, "Pada anak: metastasis neuroblastoma, di luar cakupan v1", None), "10-19": -5, "20-39": -2, "40-59": 3, "60+": 3},
    "bone_class": {"spine_body": 3, "flat_bone": 2, "long_bone": (2, "Terutama di bagian proksimal; lesi di distal siku atau lutut jarang", None), "sacrum": 2, "craniofacial": 1, "small_tubular_hand_foot": -2},
    "longitudinal": {"metaphysis": 1, "diaphysis": 1, "metadiaphysis": 1, "epiphysis_apophysis": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": (0, "Metastasis kortikal: khas pada karsinoma paru", None)},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": (2, "Tumor primer: prostat, payudara, karsinoid, urotelial", None)},
    "margin_lodwick": {"IA": -2, "IB": 1, "IC": 2, "II": 2, "III": 2},
    "cortex": {"destruction": 2, "focal_breach": 1, "expansion_shell": (0, "Lesi ekspansil (blow-out): karsinoma ginjal dan tiroid", None), "intact": 0},
    "soft_tissue_mass": {"present": 1},
    "periosteal": {"none": 1, "lamellated": 0, "codman": 0, "spiculated": 0, "solid_thin": 0},
    "matrix": {"none": 2, "osteoid": -2, "chondroid": -2, "ground_glass": -5},
    "multiplicity": {"multiple": 3, "solitary": 0},
    "clinical_flags": {"known_primary_malignancy": 3},
  }),
  pitfalls_id=["Lesi soliter pada pasien dengan riwayat kanker tetap memerlukan biopsi; hingga sepertiga di antaranya dapat merupakan tumor primer lain.", "Metastasis sklerotik dan enostosis: nilai ambang atenuasi CT dapat membantu membedakan keduanya (S-01)."])

E(id="osteomyelitis", name_en="Osteomyelitis (incl. Brodie abscess)", name_id="Osteomielitis (termasuk abses Brodie)",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Infeksi tulang; pada anak umumnya hematogen dan mengenai metafisis; spektrum radiografisnya bervariasi dari lesi litik agresif dengan reaksi periosteal lamelar hingga abses Brodie bertepi sklerotik yang dapat melintasi fisis.",
  source_ids=["S-01", "S-10", "S-04"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 3, "10-19": 2, "20-39": (2, "Abses Brodie sering dijumpai pada dewasa muda", None), "40-59": 1, "60+": 1},
    "bone_class": {"long_bone": 2, "spine_body": (1, "Spondilodiskitis melibatkan diskus intervertebralis dan dua korpus vertebra yang berdekatan", None), "flat_bone": 0, "small_tubular_hand_foot": 1},
    "longitudinal": {"metaphysis": 3, "epiphysis_apophysis": (1, "Abses Brodie dapat melintasi fisis", None), "diaphysis": 1, "metadiaphysis": 1},
    "transverse": {"central": 2, "eccentric": 0, "cortical": 1},
    "density": {"lytic": 2, "mixed": 2, "sclerotic": (1, "Osteomyelitis kronik atau sklerosing", None)},
    "margin_lodwick": {"IA": (3, "Abses Brodie: lesi lusen dengan tepi sklerotik tebal", None), "IB": 0, "IC": 1, "II": 2, "III": 1},
    "cortex": {"intact": 1, "focal_breach": (1, "Kloaka", None), "destruction": 1, "endosteal_scalloping": (1, "Erosi dan penipisan korteks di sekitar abses", None)},
    "soft_tissue_mass": {"present": (1, "Pembengkakan jaringan lunak difus lebih khas daripada massa yang berbatas jelas", None)},
    "periosteal": {"lamellated": 2, "solid_thin": 2, "codman": 1, "spiculated": 0, "none": 0},
    "matrix": {"none": 2, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "clinical_flags": {"fever_or_infection_signs": 3},
  }),
  rules=[
    {"id": "om_all_four_aggressive_signs", "when": {"margin_lodwick": ["IC", "II", "III"], "cortex": ["destruction"], "periosteal": ["lamellated", "spiculated", "codman"]}, "weight": 1,
     "note_id": "Kombinasi tanda agresif mempunyai nilai diagnostik tinggi untuk keganasan atau infeksi; infeksi tetap termasuk dalam diagnosis banding", "source_ids": ["S-10"]},
  ],
  pitfalls_id=["Merupakan diagnosis banding terpenting Ewing sarcoma dan LCH pada anak, serta lymphoma dan metastasis pada dewasa, karena gambarannya serupa.", "Skeletal tuberculosis: destruksi dengan sedikit sklerosis reaktif dan reaksi periosteal minimal; penting di Indonesia."])

# ---------------------------------------------------------------- write
for e in ENTITIES:
    e.setdefault("rules", [])
    e.setdefault("aliases", [])
    e.setdefault("pitfalls_id", [])
    finalize(e)
    (OUT / f"{e['id']}.json").write_text(json.dumps(e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(ENTITIES)} entities to {OUT}")
