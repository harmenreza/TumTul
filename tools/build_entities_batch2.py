#!/usr/bin/env python3
"""Generate data/entities/*.json for batch 2 (remaining v1 scope: long bones + pelvis + spine).

Same notation as build_entities_batch1.py. Run: python3 tools/build_entities_batch2.py
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_entities_batch1 import W, OUT, finalize  # reuse helpers; importing also regenerates batch 1

ENTITIES = []
def E(**kw): ENTITIES.append(kw)

# ---------------------------------------------------------------- osteogenic variants
E(id="osteosarcoma_parosteal", name_en="Parosteal osteosarcoma", name_id="Osteosarkoma parosteal",
  who_group="osteogenic", behaviour="malignant",
  definition_id="Osteosarcoma permukaan derajat rendah pada dewasa muda; tampak sebagai massa terosifikasi padat yang melekat dengan dasar lebar pada permukaan metafisis (klasik di sisi posterior femur distal), dengan celah lusen tipis di antara massa dan korteks.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": -5, "10-19": 1, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (2, "Paling sering di sisi posterior femur distal", None), "flat_bone": -2, "spine_body": -5},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": -2, "epiphysis_apophysis": -2},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -5},
    "density": {"sclerotic": (3, "Massa terosifikasi padat, lebih padat di pusat daripada di tepi (kebalikan dari myositis ossificans)", None), "mixed": 1, "lytic": -5},
    "cortex": {"intact": (1, "Celah radiolusen tipis di antara massa dan korteks (string sign) pada tahap awal", None), "focal_breach": 0, "destruction": -2},
    "soft_tissue_mass": {"present": 1, "absent": 0},
    "periosteal": {"none": 1, "codman": -2, "lamellated": -2, "spiculated": -2},
    "matrix": {"osteoid": 3, "none": -2, "chondroid": -2, "ground_glass": -5},
  }),
  pitfalls_id=["Myositis ossificans: zona osifikasi matur terletak di tepi, bukan di pusat, dan terpisah dari korteks.", "Osteochondroma sesil: terdapat kontinuitas medula dengan tulang induk; pada parosteal osteosarcoma tidak."])

E(id="osteosarcoma_periosteal", name_en="Periosteal osteosarcoma", name_id="Osteosarkoma periosteal",
  who_group="osteogenic", behaviour="malignant",
  definition_id="Osteosarcoma permukaan derajat menengah yang dominan kondroblastik, di diafisis tulang panjang pada remaja dan dewasa muda; tampak sebagai erosi permukaan korteks (saucerization) dengan spikula yang tegak lurus terhadap korteks.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": 0, "10-19": 3, "20-39": 2, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": (3, "Femur dan tibia", None), "flat_bone": -2},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 2, "metaphysis": 0, "epiphysis_apophysis": -5},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -2},
    "density": {"lytic": 1, "mixed": 2, "sclerotic": 0},
    "cortex": {"intact": (1, "Korteks menebal dengan erosi permukaan dangkal (saucerization), tanpa invasi medula", None), "focal_breach": 0, "destruction": -2, "endosteal_scalloping": -2},
    "soft_tissue_mass": {"present": 2, "absent": -2},
    "periosteal": {"spiculated": (3, "Spikula tegak lurus terhadap korteks yang meluas ke dalam massa", None), "codman": 2, "lamellated": 1, "none": -2, "solid_thin": -2},
    "matrix": {"chondroid": 2, "osteoid": 1, "none": 0, "ground_glass": -5},
  }),
  pitfalls_id=["Periosteal chondroma: lebih kecil, berbatas tegas dengan buttress sklerotik, tanpa spikula agresif.", "High-grade surface osteosarcoma: tampak lebih agresif dan dapat menginvasi medula."])

E(id="osteosarcoma_telangiectatic", name_en="Telangiectatic osteosarcoma", name_id="Osteosarkoma telangiektatik",
  who_group="osteogenic", behaviour="malignant",
  definition_id="Varian osteosarcoma derajat tinggi yang didominasi rongga berisi darah; tampak sebagai lesi litik ekspansil di metafisis pada remaja sehingga menyerupai aneurysmal bone cyst.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 1, "40-59": -2, "60+": -2},
    "bone_class": {"long_bone": 3, "flat_bone": 1},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 1, "central": 1, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": (3, "Hampir seluruhnya litik; matriks minimal", None), "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IA": -5, "IB": 0, "IC": 2, "II": 2, "III": 1},
    "cortex": {"expansion_shell": (1, "Ekspansi menyerupai balon (ballooning) dapat menyerupai ABC", None), "focal_breach": 1, "destruction": 2, "intact": -2},
    "soft_tissue_mass": {"present": 2, "absent": -2},
    "periosteal": {"codman": 2, "lamellated": 1, "spiculated": 1, "shell": 0, "none": -2},
    "matrix": {"none": 2, "osteoid": (1, "Fokus osteoid kecil di septa atau di komponen padat perifer", None), "chondroid": -5, "ground_glass": -5},
  }),
  rules=[
    {"id": "tos_abc_mimic_aggressive", "when": {"cortex": ["expansion_shell", "focal_breach", "destruction"], "margin_lodwick": ["IC", "II", "III"]}, "weight": 1,
     "note_id": "Lesi ekspansil dengan margin agresif: telangiectatic osteosarcoma harus dipertimbangkan sebelum menyimpulkan ABC", "source_ids": ["S-01", "S-15"]},
  ],
  pitfalls_id=["ABC merupakan diagnosis banding utama karena gambarannya serupa; komponen jaringan padat yang menyangat pada MRI dan nodularitas septa membedakan keduanya.", "Fluid-fluid level tidak spesifik."])

# ---------------------------------------------------------------- chondrogenic (surface / variants)
E(id="periosteal_chondroma", name_en="Periosteal (juxtacortical) chondroma", name_id="Kondroma periosteal (jukstakortikal)",
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan jinak di permukaan tulang, di bawah periosteum; mengerosi korteks sehingga terbentuk cekungan dangkal (saucerization) dengan tepi sklerotik dan buttress periosteal di kedua ujungnya.",
  source_ids=["S-01", "S-25", "S-18"],
  feature_weights=W(["S-01", "S-25"], {
    "age_group": {"0-9": 1, "10-19": 2, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (3, "Humerus proksimal dan femur", None), "small_tubular_hand_foot": 2, "flat_bone": -2, "spine_body": -5},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -2},
    "density": {"lytic": 1, "mixed": 1, "sclerotic": -2},
    "cortex": {"intact": (1, "Cekungan dangkal (saucerization) bertepi sklerotik dengan buttress periosteal di tepinya", None), "focal_breach": -2, "destruction": -5, "endosteal_scalloping": -2},
    "soft_tissue_mass": {"present": 0, "absent": 1},
    "periosteal": {"solid_thin": (1, "Buttress tulang matur di tepi lesi", None), "none": 1, "spiculated": -5, "codman": -5, "lamellated": -2},
    "matrix": {"chondroid": 2, "none": 1, "osteoid": -5, "ground_glass": -5},
    "size_cm": {"<2": 1, "2-5": 1, ">5": (-2, "Lesi kondroid permukaan berukuran >5 cm lebih mengarah ke periosteal chondrosarcoma", ["S-18"])},
  }),
  pitfalls_id=["Periosteal osteosarcoma dan periosteal chondrosarcoma merupakan diagnosis banding utama lesi kondroid permukaan.", "Tidak terdapat kontinuitas medula dengan tulang induk (berbeda dengan osteochondroma)."])

E(id="chondromyxoid_fibroma", name_en="Chondromyxoid fibroma", name_id="Fibroma kondromiksoid", aliases=["CMF"],
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan jinak yang jarang, pada dewasa muda; tampak sebagai lesi litik eksentrik berlobulasi di metadiafisis tulang panjang (klasik di tibia proksimal) dengan tepi sklerotik tebal dan jarang menunjukkan mineralisasi matriks.",
  source_ids=["S-01", "S-06", "S-18"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 2, "40-59": 0, "60+": -2},
    "bone_class": {"long_bone": (3, "Paling sering di tibia proksimal", None), "flat_bone": 1, "small_tubular_hand_foot": 1, "spine_body": -2},
    "longitudinal": {"metadiaphysis": 3, "metaphysis": 2, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 3, "central": 0, "cortical": 1, "juxtacortical_surface": -2},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IA": (3, "Tepi sklerotik tebal berlobulasi (scalloped)", None), "IB": 0, "IC": -5, "II": -5, "III": -5},
    "cortex": {"expansion_shell": 2, "intact": 1, "endosteal_scalloping": 1, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 2, "shell": 1, "lamellated": (-2, "Reaksi periosteal lamelar jarang, tetapi pernah dilaporkan pada CMF", None), "spiculated": -5, "codman": -5},
    "matrix": {"none": (2, "Matriks kondroid termineralisasi jarang tampak pada radiograf", ["S-18"]), "chondroid": 0, "osteoid": -5, "ground_glass": -2},
    "size_cm": {"<2": 0, "2-5": 1, ">5": 0},
  }),
  pitfalls_id=["NOF dan ABC merupakan diagnosis banding utama lesi eksentrik metadiafisis pada remaja.", "Pseudotrabekulasi dapat memberi kesan multilokuler."])

E(id="clear_cell_chondrosarcoma", name_en="Clear cell chondrosarcoma", name_id="Kondrosarkoma sel jernih",
  who_group="chondrogenic", behaviour="malignant",
  definition_id="Chondrosarcoma derajat rendah yang jarang, pada dewasa, dan khas mengenai epifisis proksimal tulang panjang (femur, humerus); tampak litik dengan batas relatif tegas sehingga menyerupai chondroblastoma pada pasien yang lebih tua.",
  source_ids=["S-01", "S-18"],
  feature_weights=W(["S-01", "S-18"], {
    "age_group": {"0-9": -5, "10-19": -2, "20-39": 2, "40-59": 3, "60+": 1},
    "bone_class": {"long_bone": (3, "Femur proksimal dan humerus proksimal", None), "flat_bone": -2, "spine_body": -2},
    "longitudinal": {"epiphysis_apophysis": (3, "Lesi epifisis pada dewasa: pertimbangkan bersama GCTB", None), "metaphysis": 0, "diaphysis": -5},
    "transverse": {"central": 1, "eccentric": 1, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": -2},
    "margin_lodwick": {"IA": 1, "IB": 2, "IC": 1, "II": -2, "III": -5},
    "cortex": {"intact": 1, "expansion_shell": 1, "endosteal_scalloping": 0, "destruction": -2},
    "soft_tissue_mass": {"present": 0, "absent": 1},
    "periosteal": {"none": 2, "spiculated": -5, "codman": -5},
    "matrix": {"chondroid": 1, "none": 1, "osteoid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Gambaran chondroblastoma pada dewasa dengan fisis tertutup: pertimbangkan clear cell chondrosarcoma.", "GCTB di epifisis merupakan diagnosis banding utama lainnya."])

# ---------------------------------------------------------------- fibro-osseous / fibrogenic
E(id="adamantinoma_ofd_spectrum", name_en="Osteofibrous dysplasia – adamantinoma spectrum", name_id="Spektrum displasia osteofibrosa – adamantinoma", aliases=["OFD", "adamantinoma"],
  who_group="other_mesenchymal", behaviour="intermediate_locally_aggressive",
  definition_id="Spektrum lesi fibro-oseus yang berpusat di korteks anterior diafisis tibia: osteofibrous dysplasia (OFD; jinak, pada anak), OFD-like adamantinoma, dan adamantinoma klasik (ganas derajat rendah, pada dewasa muda). Radiograf menunjukkan lesi multilokuler berdensitas campuran dengan ekspansi tulang dan pembengkokan tibia ke anterior (anterior bowing).",
  source_ids=["S-01", "S-13"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": (2, "OFD paling sering dijumpai pada dekade pertama", None), "10-19": 2, "20-39": (3, "Adamantinoma klasik: dekade kedua hingga ketiga", None), "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (3, "Tibia pada 80–85% kasus; kadang disertai lesi di fibula ipsilateral", None), "flat_bone": -5, "spine_body": -5, "small_tubular_hand_foot": -5},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 1, "metaphysis": -2, "epiphysis_apophysis": -5},
    "transverse": {"cortical": (3, "Korteks anterior tibia", None), "eccentric": 1, "central": -2, "juxtacortical_surface": -2},
    "density": {"mixed": 3, "lytic": 1, "sclerotic": 1},
    "margin_lodwick": {"IA": 2, "IB": 1, "IC": 0, "II": -5, "III": -5},
    "cortex": {"expansion_shell": (2, "Ekspansi tulang dan anterior bowing tibia", None), "intact": 1, "focal_breach": 0, "destruction": -2},
    "soft_tissue_mass": {"present": (0, "Komponen jaringan lunak mengarah ke adamantinoma, bukan OFD", None)},
    "periosteal": {"none": 1, "solid_thin": 1, "spiculated": -5, "codman": -2},
    "matrix": {"none": 1, "ground_glass": 1, "osteoid": -2, "chondroid": -5},
  }),
  pitfalls_id=["Radiograf tidak dapat membedakan OFD dari adamantinoma secara andal; usia >20 tahun, nyeri, destruksi korteks, dan komponen jaringan lunak lebih mendukung adamantinoma.", "Fibrous dysplasia pada tibia biasanya terletak sentral intrameduler, bukan di korteks anterior."])

E(id="desmoplastic_fibroma", name_en="Desmoplastic fibroma of bone", name_id="Fibroma desmoplastik tulang",
  who_group="fibrogenic", behaviour="intermediate_locally_aggressive",
  definition_id="Padanan intraoseus dari fibromatosis desmoid; tumor fibrosa agresif lokal yang jarang, pada dewasa muda, tampak litik ekspansil dengan pseudotrabekulasi kasar.",
  source_ids=["S-01", "S-13"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 0, "10-19": 2, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (2, "Femur, tibia, humerus", None), "flat_bone": (2, "Pelvis", None), "craniofacial": (2, "Mandibula", None), "spine_body": 0},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"central": 2, "eccentric": 1, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IB": 2, "IC": 1, "IA": 0, "II": -2, "III": -5},
    "cortex": {"expansion_shell": 2, "focal_breach": 1, "endosteal_scalloping": 1, "destruction": 0, "intact": 0},
    "soft_tissue_mass": {"present": 0},
    "periosteal": {"none": 1, "shell": 1, "spiculated": -5, "codman": -2},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Intensitas sinyal rendah pada sekuens T2 (kolagen) membantu diagnosis pada MRI.", "Diagnosis banding: GCTB, ABC, fibrosarcoma, dan fibrous dysplasia."])

# ---------------------------------------------------------------- haematopoietic
E(id="primary_bone_lymphoma", name_en="Primary lymphoma of bone", name_id="Limfoma tulang primer",
  who_group="haematopoietic", behaviour="malignant",
  definition_id="Non-Hodgkin lymphoma (umumnya diffuse large B-cell lymphoma) yang berasal dari tulang; tampak sebagai lesi permeatif pada dewasa paruh baya dengan massa jaringan lunak besar yang tidak sebanding dengan destruksi korteks.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 3},
    "bone_class": {"long_bone": (2, "Paling sering di femur", None), "flat_bone": 2, "spine_body": 2, "sacrum": 1},
    "longitudinal": {"diaphysis": 2, "metadiaphysis": 2, "metaphysis": 2, "epiphysis_apophysis": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": (1, "Pola sklerotik atau campuran dapat dijumpai", None)},
    "margin_lodwick": {"IA": -5, "IB": -2, "IC": 1, "II": 3, "III": 3},
    "cortex": {"intact": (2, "Korteks relatif utuh meskipun massa besar: pertumbuhan tumor melalui kanalis Havers", None), "focal_breach": 1, "destruction": 1, "expansion_shell": -5},
    "soft_tissue_mass": {"present": 3, "absent": -2},
    "periosteal": {"none": 1, "lamellated": 1, "solid_thin": 0, "spiculated": 0, "codman": 0, "shell": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": 1},
  }),
  rules=[
    {"id": "lymphoma_soft_tissue_without_destruction", "when": {"soft_tissue_mass": ["present"], "cortex": ["intact", "focal_breach"]}, "weight": 2,
     "note_id": "Massa jaringan lunak besar tanpa destruksi korteks yang nyata: pola tumor sel bulat kecil (small round cell tumour)", "source_ids": ["S-01"]},
  ],
  pitfalls_id=["Radiograf dapat tampak hampir normal meskipun MRI menunjukkan penggantian sumsum tulang yang luas.", "Diagnosis banding pada dewasa: metastasis, plasma cell myeloma, dan Ewing sarcoma pada dewasa."])

# ---------------------------------------------------------------- non-neoplastic
E(id="bone_infarct", name_en="Medullary bone infarct", name_id="Infark tulang meduler",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Nekrosis iskemik sumsum tulang di metafisis atau diafisis; pada fase matur tampak sebagai area berdensitas campuran dengan tepi sklerotik serpiginosa, tanpa ekspansi tulang maupun endosteal scalloping; sering multipel pada penggunaan kortikosteroid, anemia sel sabit, atau penyakit dekompresi (Caisson).",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"long_bone": (3, "Femur distal, tibia proksimal, humerus proksimal", None), "flat_bone": (-2, "Jarang dijumpai di tulang pipih", None), "spine_body": -2},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": (-2, "Nekrosis di epifisis tergolong osteonekrosis (nekrosis avaskular), bukan medullary bone infarct", None)},
    "transverse": {"central": 3, "eccentric": -2, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"mixed": 2, "sclerotic": (2, "Fase lanjut: sklerosis serpiginosa heterogen", None), "lytic": 0},
    "margin_lodwick": {"IA": (2, "Tepi sklerotik serpiginosa, bukan berlobulasi", None), "IB": 0, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 3, "endosteal_scalloping": (-2, "Tidak menimbulkan endosteal scalloping; hal ini membedakannya dari enchondroma", None), "expansion_shell": -5, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -2, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 1, "chondroid": (0, "Kalsifikasi pada infark dapat menyerupai matriks kondroid; pola serpiginosa di perifer merupakan kunci pembeda", None), "osteoid": -2, "ground_glass": -2},
    "multiplicity": {"multiple": (2, "Multipel: penggunaan kortikosteroid, anemia sel sabit, penyakit dekompresi (Caisson), pankreatitis", None)},
  }),
  pitfalls_id=["Enchondroma merupakan diagnosis banding terpenting karena gambarannya serupa; medullary bone infarct tidak menimbulkan endosteal scalloping dan memiliki tepi serpiginosa.", "Transformasi menjadi sarkoma pada infark tulang sangat jarang, tetapi pernah dilaporkan."])

E(id="paget_disease", name_en="Paget disease of bone", name_id="Penyakit Paget tulang",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Gangguan remodeling tulang pada usia lanjut dengan fase litik, campuran, dan sklerotik; tulang membesar dengan korteks menebal dan trabekula kasar; pada tulang panjang, proses dimulai di subartikular dan meluas ke arah diafisis dengan batas depan berbentuk nyala api (flame-shaped).",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -5, "10-19": -5, "20-39": -2, "40-59": 2, "60+": 3},
    "bone_class": {"flat_bone": (3, "Pelvis: penebalan garis iliopektineal", None), "spine_body": (3, "Picture-frame vertebra", None), "long_bone": (2, "Femur dan tibia; disertai bowing", None), "craniofacial": (2, "Osteoporosis circumscripta, kemudian gambaran cotton-wool", None), "sacrum": 1},
    "longitudinal": {"epiphysis_apophysis": (2, "Dimulai di ujung subartikular tulang panjang", None), "metaphysis": 1, "diaphysis": (1, "Lesi litik dengan batas depan berbentuk nyala api (flame-shaped) yang meluas ke arah diafisis", None), "metadiaphysis": 1},
    "transverse": {"central": 2, "cortical": 1, "eccentric": -2, "juxtacortical_surface": -5},
    "density": {"mixed": 3, "sclerotic": 2, "lytic": 1},
    "margin_lodwick": {"IB": (1, "Batas depan lesi litik tegas, berbentuk baji atau nyala api, pada fase litik", None), "IA": 0, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": (1, "Penebalan korteks disertai pembesaran tulang merupakan gambaran kunci", None), "expansion_shell": (1, "Pembesaran tulang, bukan ekspansi kistik", None), "destruction": (-2, "Destruksi yang baru timbul atau massa: curigai transformasi sarkomatosa (Paget sarcoma)", None)},
    "soft_tissue_mass": {"present": -2},
    "periosteal": {"none": 2, "spiculated": -5, "codman": -5, "lamellated": -5},
    "matrix": {"none": 1, "osteoid": -2, "chondroid": -5, "ground_glass": -2},
    "multiplicity": {"multiple": (2, "Poliostotik pada sebagian besar kasus", None)},
  }),
  pitfalls_id=["Fase litik murni (osteoporosis circumscripta, lesi litik flame-shaped) dapat menyerupai keganasan; pembesaran tulang dan penebalan korteks membedakannya.", "Metastasis osteoblastik dan lymphoma merupakan diagnosis banding pada fase sklerotik."])

E(id="brown_tumour", name_en="Brown tumour of hyperparathyroidism", name_id="Brown tumor hiperparatiroidisme",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Lesi reparatif kaya sel raksasa akibat hiperparatiroidisme (primer, atau sekunder pada gagal ginjal); tampak sebagai lesi litik ekspansil berbatas tegas, sering multipel, disertai tanda resorpsi subperiosteal di lokasi lain.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"flat_bone": (2, "Pelvis, iga", None), "long_bone": 1, "craniofacial": (1, "Mandibula", None), "small_tubular_hand_foot": (1, "Cari resorpsi subperiosteal di sisi radial falang", None), "spine_body": 0},
    "longitudinal": {"metaphysis": 1, "diaphysis": 1, "metadiaphysis": 1, "epiphysis_apophysis": 0},
    "transverse": {"central": 1, "eccentric": 1, "cortical": 1, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": (-2, "Sklerosis hanya tampak setelah terapi hiperparatiroidisme", None)},
    "margin_lodwick": {"IB": 2, "IA": 1, "IC": -2, "II": -5, "III": -5},
    "cortex": {"expansion_shell": 2, "intact": 1, "endosteal_scalloping": 1, "focal_breach": (0, "Korteks terputus fokal lazim dijumpai pada fraktur patologis", None), "destruction": (-2, "Destruksi luas dapat tampak bila terjadi fraktur patologis pada lesi", None)},
    "soft_tissue_mass": {"present": (-2, "Komponen jaringan lunak dapat tampak bila terjadi fraktur patologis pada lesi", None)},
    "periosteal": {"none": 2, "shell": 1, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": (3, "Multipel pada pasien dengan osteodistrofi renal atau hiperparatiroidisme", None)},
  }),
  pitfalls_id=["Tanpa data biokimia (kadar kalsium dan PTH), tidak dapat dibedakan dari GCTB, baik secara histologis maupun radiologis.", "Cari resorpsi subperiosteal, rugger-jersey spine, dan salt-and-pepper skull."])

E(id="enostosis", name_en="Enostosis (bone island)", name_id="Enostosis (bone island)",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Fokus tulang kompak matur di dalam tulang spongiosa; tampak sebagai lesi sklerotik kecil dan homogen dengan tepi berspikula halus (thorny radiation) yang menyatu dengan trabekula di sekitarnya; merupakan temuan insidental tersering di antara lesi sklerotik.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 0, "10-19": 1, "20-39": 2, "40-59": 2, "60+": 2},
    "bone_class": {"flat_bone": (2, "Pelvis", None), "long_bone": (2, "Femur proksimal", None), "spine_body": 2, "sacrum": 1, "small_tubular_hand_foot": 1},
    "longitudinal": {"epiphysis_apophysis": 1, "metaphysis": 2, "metadiaphysis": 1, "diaphysis": 0},
    "transverse": {"central": 2, "eccentric": 1, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"sclerotic": (3, "Sklerotik homogen dengan densitas setara korteks", None), "mixed": -5, "lytic": -5},
    "cortex": {"intact": 3, "destruction": -5, "expansion_shell": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -5, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": (2, "Bukan matriks tumor: tulang kompak homogen dengan tepi berspikula halus", None), "osteoid": -2, "chondroid": -5, "ground_glass": -5},
    "size_cm": {"<2": 2, "2-5": (0, "Giant bone island (>2 cm) pernah dilaporkan; pertambahan ukuran >25% dalam 6 bulan memerlukan evaluasi lebih lanjut", None), ">5": -2},
    "multiplicity": {"multiple": (1, "Multipel periartikular: osteopoikilosis", None)},
    "clinical_flags": {"known_primary_malignancy": (-2, "Bila terdapat riwayat keganasan, metastasis sklerotik harus disingkirkan (nilai ambang atenuasi CT, sidik tulang)", None)},
  }),
  pitfalls_id=["Metastasis sklerotik (prostat, payudara) merupakan diagnosis banding utama; rerata atenuasi CT >885 HU mendukung enostosis (S-01).", "Osteoid osteoma dan osteoma terletak di korteks atau permukaan tulang, bukan di tulang spongiosa."])

E(id="stress_fracture", name_en="Stress / insufficiency fracture", name_id="Fraktur stres / insufisiensi",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Fraktur akibat beban berulang pada tulang normal (fatigue fracture) atau akibat beban normal pada tulang yang lemah (insufficiency fracture); pada radiograf tampak sebagai garis lusen di korteks yang tegak lurus terhadap korteks, disertai sklerosis dan reaksi periosteal solid yang dapat menyerupai tumor.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 1, "10-19": 2, "20-39": 2, "40-59": 1, "60+": (2, "Fraktur insufisiensi pada osteoporosis", None)},
    "bone_class": {"long_bone": (3, "Tibia, femur, metatarsal", None), "sacrum": (2, "Fraktur insufisiensi sakrum pada usia lanjut", None), "spine_posterior": (1, "Spondilolisis (pars interartikularis)", None), "flat_bone": 1, "small_tubular_hand_foot": 2},
    "longitudinal": {"diaphysis": 2, "metaphysis": 2, "metadiaphysis": 2, "epiphysis_apophysis": 0},
    "transverse": {"cortical": 3, "central": 1, "eccentric": 0, "juxtacortical_surface": 0},
    "density": {"sclerotic": (2, "Pita sklerotik tegak lurus terhadap trabekula", None), "mixed": 1, "lytic": (0, "Garis lusen tipis di korteks", None)},
    "margin_lodwick": {"IA": 0, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": 1, "focal_breach": (1, "Garis fraktur di korteks", None), "destruction": -5, "expansion_shell": -5},
    "soft_tissue_mass": {"present": -5, "absent": 1},
    "periosteal": {"solid_thin": (3, "Reaksi periosteal solid atau fusiform di sekitar garis fraktur", None), "none": 1, "lamellated": 0, "spiculated": -5, "codman": -2},
    "matrix": {"none": 2, "osteoid": -2, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Kalus yang tampak agresif pada fase penyembuhan dapat menyerupai osteosarcoma; garis fraktur linier dan riwayat pembebanan berulang merupakan kunci diagnosis.", "Pada pasien kanker, pembedaan fraktur insufisiensi dari fraktur patologis memerlukan MRI."])

E(id="skeletal_tuberculosis", name_en="Skeletal tuberculosis", name_id="Tuberkulosis tulang",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Infeksi granulomatosa kronik pada tulang, tersering berupa spondilitis tuberkulosis (penyakit Pott) dengan keterlibatan paradiskal dan abses dingin; di tulang panjang tampak sebagai destruksi litik yang melintasi fisis, dengan sklerosis reaktif dan reaksi periosteal yang sangat minimal. Penting di wilayah endemik.",
  source_ids=["S-01", "S-10"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 1, "10-19": 1, "20-39": 2, "40-59": 2, "60+": 1},
    "bone_class": {"spine_body": (2, "Spondilitis tuberkulosis: mengenai korpus vertebra yang berdekatan, disertai destruksi diskus intervertebralis dan abses paravertebra", None), "long_bone": 1, "small_tubular_hand_foot": (1, "Daktilitis tuberkulosis (spina ventosa) pada anak", None), "flat_bone": 1, "sacrum": 1},
    "longitudinal": {"epiphysis_apophysis": (2, "Dapat melintasi fisis, seperti abses Brodie", None), "metaphysis": 2, "diaphysis": 0},
    "transverse": {"central": 2, "eccentric": 1, "cortical": -2, "juxtacortical_surface": -2},
    "density": {"lytic": (2, "Destruksi dengan sedikit sklerosis reaktif", None), "mixed": (1, "Bentuk kronik dapat tampak campuran dengan komponen sklerosis", None), "sclerotic": -2},
    "margin_lodwick": {"IB": 1, "IC": 2, "II": 1, "III": 0, "IA": (1, "Tuberkulosis kronik dapat bertepi sklerotik dan menyerupai abses Brodie", None)},
    "cortex": {"destruction": 2, "focal_breach": 1, "intact": 0, "expansion_shell": (1, "Spina ventosa: ekspansi diafisis tulang tubular kecil", None)},
    "soft_tissue_mass": {"present": (1, "Abses dingin, kadang berkalsifikasi, dengan ukuran yang tidak sebanding dengan nyeri atau tanda radang", None)},
    "periosteal": {"none": (2, "Reaksi periosteal yang minimal merupakan ciri pembeda dari osteomyelitis piogenik", None), "present_unspecified": (0, "Reaksi periosteal ringan dapat dijumpai pada tuberkulosis tulang panjang", None), "solid_thin": 0, "lamellated": -2, "spiculated": -5, "codman": -2},
    "matrix": {"none": 2, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": 1},
    "clinical_flags": {"fever_or_infection_signs": 2},
  }),
  pitfalls_id=["Spondilitis tuberkulosis dan metastasis: tuberkulosis melibatkan diskus intervertebralis dan dua korpus vertebra yang berdekatan disertai abses paravertebra, sedangkan metastasis biasanya tidak mengenai diskus.", "Di tulang panjang, dapat menyerupai Ewing sarcoma, LCH, dan osteomyelitis piogenik."])

E(id="intraosseous_ganglion_geode", name_en="Intraosseous ganglion / subchondral cyst (geode)", name_id="Ganglion intraoseus / kista subkondral (geode)",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Lesi kistik subkondral dengan tepi sklerotik pada dewasa: intraosseous ganglion (tanpa artropati) atau geode (pada osteoartritis, artritis reumatoid, CPPD, atau osteonekrosis); merupakan lesi epifisis jinak tersering pada dewasa.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -5, "10-19": -2, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"long_bone": (2, "Di sekitar sendi panggul, lutut, pergelangan kaki, dan pergelangan tangan", None), "flat_bone": (1, "Asetabulum", None), "small_tubular_hand_foot": 1, "spine_body": -5},
    "longitudinal": {"epiphysis_apophysis": 3, "metaphysis": 0, "diaphysis": -5, "metadiaphysis": -5},
    "transverse": {"eccentric": 1, "central": 0, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": -2, "sclerotic": -5},
    "margin_lodwick": {"IA": 3, "IB": 0, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 2, "expansion_shell": 0, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -5, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "size_cm": {"<2": 2, "2-5": 0, ">5": -5},
  }),
  pitfalls_id=["Geode disertai tanda artropati pada sendi yang sama; intraosseous ganglion tidak.", "Pada dewasa, GCTB dan clear cell chondrosarcoma merupakan diagnosis banding untuk lesi epifisis yang lebih besar."])

E(id="intraosseous_lipoma", name_en="Intraosseous lipoma", name_id="Lipoma intraoseus",
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Tumor lemak jinak intrameduler, klasik di kalkaneus dan regio intertrokanter femur proksimal; tampak sebagai lesi lusen dengan tepi sklerotik tipis, sering disertai kalsifikasi distrofik sentral akibat nekrosis lemak.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 3, "60+": 1},
    "bone_class": {"calcaneus": (3, "Kalkaneus: diagnosis banding klasik untuk lesi lusen berbatas tegas", None), "long_bone": (2, "Regio intertrokanter femur proksimal", None), "flat_bone": 0, "spine_body": -2},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2, "not_applicable": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": (-2, "Varian intrakortikal pernah dilaporkan", None), "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": (1, "Kalsifikasi sentral di dalam lesi lusen", None), "sclerotic": -2},
    "margin_lodwick": {"IA": 3, "IB": 1, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 2, "expansion_shell": 0, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 1, "osteoid": (0, "Kalsifikasi distrofik sentral bukan matriks osteoid tumor, tetapi dapat tampak serupa", None), "chondroid": -2, "ground_glass": -2},
  }),
  pitfalls_id=["Simple bone cyst di kalkaneus dan pseudokista (penipisan trabekula di segitiga Ward) merupakan diagnosis banding utama.", "CT scan atau MRI mengonfirmasi komponen lemak."])

E(id="bpop_nora_lesion", name_en="Bizarre parosteal osteochondromatous proliferation (Nora lesion)", name_id="Proliferasi osteokondromatosa parosteal bizar (lesi Nora)", aliases=["BPOP"],
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Proliferasi osteokartilaginosa reaktif di permukaan tulang, klasik pada tulang tubular tangan dan kaki dewasa muda; massa termineralisasi melekat pada korteks tanpa kontinuitas korteks dan medula dengan tulang induk, sedangkan korteks tulang induk tetap utuh.",
  source_ids=["S-01", "S-25"],
  feature_weights=W(["S-01", "S-25"], {
    "age_group": {"0-9": 0, "10-19": 1, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"small_tubular_hand_foot": 3, "long_bone": 1, "flat_bone": -5, "spine_body": -5},
    "longitudinal": {"diaphysis": 1, "metaphysis": 1, "not_applicable": 0},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -5},
    "density": {"sclerotic": 2, "mixed": 1, "lytic": -5},
    "cortex": {"intact": (2, "Korteks tulang induk utuh; tidak terdapat kontinuitas medula (berbeda dengan osteochondroma)", None), "destruction": -5},
    "soft_tissue_mass": {"present": 0, "absent": 0},
    "periosteal": {"none": 1, "spiculated": -2, "codman": -5},
    "matrix": {"osteoid": 1, "chondroid": 1, "none": 0, "ground_glass": -5},
    "size_cm": {"<2": 1, "2-5": 1, ">5": -2},
  }),
  pitfalls_id=["Parosteal osteosarcoma: lebih besar, terletak di tulang panjang, dengan string sign.", "Osteochondroma: terdapat kontinuitas korteks dan medula dengan tulang induk."])

# ---------------------------------------------------------------- write
for e in ENTITIES:
    e.setdefault("rules", []); e.setdefault("aliases", []); e.setdefault("pitfalls_id", [])
    finalize(e)
    (OUT / f"{e['id']}.json").write_text(json.dumps(e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(ENTITIES)} batch-2 entities to {OUT}")
