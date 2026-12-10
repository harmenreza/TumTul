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
  definition_id="Osteosarkoma permukaan derajat rendah pada dewasa muda; massa padat terosifikasi menempel lebar di permukaan metafisis (klasik femur distal posterior) dengan celah tipis antara massa dan korteks.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": -5, "10-19": 1, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (2, "Femur distal posterior tersering", None), "flat_bone": -2, "spine_body": -5},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": -2, "epiphysis_apophysis": -2},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -5},
    "density": {"sclerotic": (3, "Massa padat terosifikasi, lebih padat di pusat daripada tepi (kebalikan miositis osifikans)", None), "mixed": 1, "lytic": -5},
    "cortex": {"intact": (1, "Celah radiolusen tipis antara massa dan korteks (string sign) pada tahap awal", None), "focal_breach": 0, "destruction": -2},
    "soft_tissue_mass": {"present": 1, "absent": 0},
    "periosteal": {"none": 1, "codman": -2, "lamellated": -2, "spiculated": -2},
    "matrix": {"osteoid": 3, "none": -2, "chondroid": -2, "ground_glass": -5},
  }),
  pitfalls_id=["Miositis osifikans: zona osifikasi matur di tepi, bukan di pusat, dan terpisah dari korteks.", "Osteokondroma sesil: ada kontinuitas meduler; parosteal osteosarkoma tidak."])

E(id="osteosarcoma_periosteal", name_en="Periosteal osteosarcoma", name_id="Osteosarkoma periosteal",
  who_group="osteogenic", behaviour="malignant",
  definition_id="Osteosarkoma permukaan derajat menengah, dominan kondroblastik, pada diafisis tulang panjang remaja dan dewasa muda; erosi permukaan korteks (saucerization) dengan spikula tegak lurus.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": 0, "10-19": 3, "20-39": 2, "40-59": -2, "60+": -5},
    "bone_class": {"long_bone": (3, "Femur dan tibia", None), "flat_bone": -2},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 2, "metaphysis": 0, "epiphysis_apophysis": -5},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -2},
    "density": {"lytic": 1, "mixed": 2, "sclerotic": 0},
    "cortex": {"intact": (1, "Korteks menebal dengan erosi permukaan dangkal (saucerization), tanpa invasi meduler", None), "focal_breach": 0, "destruction": -2, "endosteal_scalloping": -2},
    "soft_tissue_mass": {"present": 2, "absent": -2},
    "periosteal": {"spiculated": (3, "Spikula tegak lurus dari korteks ke dalam massa", None), "codman": 2, "lamellated": 1, "none": -2, "solid_thin": -2},
    "matrix": {"chondroid": 2, "osteoid": 1, "none": 0, "ground_glass": -5},
  }),
  pitfalls_id=["Kondroma periosteal: lebih kecil, berbatas tegas dengan penyangga sklerotik, tanpa spikula agresif.", "High-grade surface osteosarcoma: tampak lebih agresif dan dapat menginvasi meduler."])

E(id="osteosarcoma_telangiectatic", name_en="Telangiectatic osteosarcoma", name_id="Osteosarkoma telangiektatik",
  who_group="osteogenic", behaviour="malignant",
  definition_id="Varian osteosarkoma derajat tinggi yang didominasi rongga berisi darah; tampak sebagai lesi litik ekspansil metafisis pada remaja sehingga meniru kista tulang aneurismal.",
  source_ids=["S-01", "S-15"],
  feature_weights=W(["S-01", "S-15"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 1, "40-59": -2, "60+": -2},
    "bone_class": {"long_bone": 3, "flat_bone": 1},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 1, "central": 1, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": (3, "Hampir seluruhnya litik; matriks minimal", None), "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IA": -5, "IB": 0, "IC": 2, "II": 2, "III": 1},
    "cortex": {"expansion_shell": (1, "Ekspansi 'balon' dapat meniru ABC", None), "focal_breach": 1, "destruction": 2, "intact": -2},
    "soft_tissue_mass": {"present": 2, "absent": -2},
    "periosteal": {"codman": 2, "lamellated": 1, "spiculated": 1, "shell": 0, "none": -2},
    "matrix": {"none": 2, "osteoid": (1, "Fokus osteoid kecil di septa atau komponen padat perifer", None), "chondroid": -5, "ground_glass": -5},
  }),
  rules=[
    {"id": "tos_abc_mimic_aggressive", "when": {"cortex": ["expansion_shell", "focal_breach", "destruction"], "margin_lodwick": ["IC", "II", "III"]}, "weight": 1,
     "note_id": "Lesi ekspansil dengan margin agresif: osteosarkoma telangiektatik harus dipertimbangkan sebelum menyebut ABC", "source_ids": ["S-01", "S-15"]},
  ],
  pitfalls_id=["Mimic utama ABC; komponen jaringan padat menyangat pada MRI dan nodularitas septa membedakan.", "Fluid-fluid level tidak spesifik."])

# ---------------------------------------------------------------- chondrogenic (surface / variants)
E(id="periosteal_chondroma", name_en="Periosteal (juxtacortical) chondroma", name_id="Kondroma periosteal (jukstakortikal)",
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan jinak di permukaan tulang di bawah periosteum; mengerosi korteks membentuk cekungan dangkal dengan tepi sklerotik dan penyangga tulang di ujungnya.",
  source_ids=["S-01", "S-25", "S-18"],
  feature_weights=W(["S-01", "S-25"], {
    "age_group": {"0-9": 1, "10-19": 2, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (3, "Humerus proksimal dan femur", None), "small_tubular_hand_foot": 2, "flat_bone": -2, "spine_body": -5},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": -2},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -2},
    "density": {"lytic": 1, "mixed": 1, "sclerotic": -2},
    "cortex": {"intact": (1, "Cekungan dangkal (saucerization) berbatas sklerotik dengan penyangga periosteal di tepi", None), "focal_breach": -2, "destruction": -5, "endosteal_scalloping": -2},
    "soft_tissue_mass": {"present": 0, "absent": 1},
    "periosteal": {"solid_thin": (1, "Penyangga (buttress) tulang matur di tepi lesi", None), "none": 1, "spiculated": -5, "codman": -5, "lamellated": -2},
    "matrix": {"chondroid": 2, "none": 1, "osteoid": -5, "ground_glass": -5},
    "size_cm": {"<2": 1, "2-5": 1, ">5": (-2, "Lesi permukaan kondroid >5 cm lebih mengarah ke kondrosarkoma periosteal", ["S-18"])},
  }),
  pitfalls_id=["Osteosarkoma periosteal dan kondrosarkoma periosteal adalah banding utama lesi kondroid permukaan.", "Tidak ada kontinuitas meduler (beda dengan osteokondroma)."])

E(id="chondromyxoid_fibroma", name_en="Chondromyxoid fibroma", name_id="Fibroma kondromiksoid", aliases=["CMF"],
  who_group="chondrogenic", behaviour="benign",
  definition_id="Tumor tulang rawan jinak langka pada dewasa muda; lesi litik eksentrik berlobulasi di metadiafisis tulang panjang (tibia proksimal klasik) dengan tepi sklerotik tebal dan jarang termineralisasi.",
  source_ids=["S-01", "S-06", "S-18"],
  feature_weights=W(["S-01", "S-06"], {
    "age_group": {"0-9": 1, "10-19": 3, "20-39": 2, "40-59": 0, "60+": -2},
    "bone_class": {"long_bone": (3, "Tibia proksimal tersering", None), "flat_bone": 1, "small_tubular_hand_foot": 1, "spine_body": -2},
    "longitudinal": {"metadiaphysis": 3, "metaphysis": 2, "diaphysis": 0, "epiphysis_apophysis": -2},
    "transverse": {"eccentric": 3, "central": 0, "cortical": 1, "juxtacortical_surface": -2},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": -5},
    "margin_lodwick": {"IA": (3, "Tepi sklerotik tebal berlobulasi (scalloped)", None), "IB": 0, "IC": -5, "II": -5, "III": -5},
    "cortex": {"expansion_shell": 2, "intact": 1, "endosteal_scalloping": 1, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 2, "shell": 1, "lamellated": (-2, "Reaksi periosteal lamelar jarang tetapi dilaporkan pada CMF", None), "spiculated": -5, "codman": -5},
    "matrix": {"none": (2, "Matriks kondroid termineralisasi jarang tampak pada radiograf", ["S-18"]), "chondroid": 0, "osteoid": -5, "ground_glass": -2},
    "size_cm": {"<2": 0, "2-5": 1, ">5": 0},
  }),
  pitfalls_id=["NOF dan ABC adalah banding utama lesi eksentrik metadiafisis pada remaja.", "Pseudotrabekulasi dapat memberi kesan multilokuler."])

E(id="clear_cell_chondrosarcoma", name_en="Clear cell chondrosarcoma", name_id="Kondrosarkoma sel jernih",
  who_group="chondrogenic", behaviour="malignant",
  definition_id="Kondrosarkoma derajat rendah langka pada dewasa yang khas mengenai epifisis tulang panjang proksimal (femur, humerus); tampak litik berbatas relatif tegas sehingga meniru kondroblastoma pada pasien yang lebih tua.",
  source_ids=["S-01", "S-18"],
  feature_weights=W(["S-01", "S-18"], {
    "age_group": {"0-9": -5, "10-19": -2, "20-39": 2, "40-59": 3, "60+": 1},
    "bone_class": {"long_bone": (3, "Femur proksimal dan humerus proksimal", None), "flat_bone": -2, "spine_body": -2},
    "longitudinal": {"epiphysis_apophysis": (3, "Lesi epifisis pada dewasa — pertimbangkan bersama GCTB", None), "metaphysis": 0, "diaphysis": -5},
    "transverse": {"central": 1, "eccentric": 1, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": -2},
    "margin_lodwick": {"IA": 1, "IB": 2, "IC": 1, "II": -2, "III": -5},
    "cortex": {"intact": 1, "expansion_shell": 1, "endosteal_scalloping": 0, "destruction": -2},
    "soft_tissue_mass": {"present": 0, "absent": 1},
    "periosteal": {"none": 2, "spiculated": -5, "codman": -5},
    "matrix": {"chondroid": 1, "none": 1, "osteoid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Kondroblastoma pada dewasa dengan fisis tertutup: pertimbangkan clear cell chondrosarcoma.", "GCTB epifisis adalah banding utama lain."])

# ---------------------------------------------------------------- fibro-osseous / fibrogenic
E(id="adamantinoma_ofd_spectrum", name_en="Osteofibrous dysplasia – adamantinoma spectrum", name_id="Spektrum displasia osteofibrosa – adamantinoma", aliases=["OFD", "adamantinoma"],
  who_group="other_mesenchymal", behaviour="intermediate_locally_aggressive",
  definition_id="Spektrum lesi fibro-oseus berbasis korteks anterior diafisis tibia: displasia osteofibrosa (jinak, anak), adamantinoma mirip-OFD, dan adamantinoma klasik (ganas derajat rendah, dewasa muda). Radiograf menunjukkan lesi multilokuler campuran dengan ekspansi dan bowing anterior.",
  source_ids=["S-01", "S-13"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": (2, "OFD mendominasi pada dekade pertama", None), "10-19": 2, "20-39": (3, "Adamantinoma klasik: dekade ke-2–3", None), "40-59": 1, "60+": -2},
    "bone_class": {"long_bone": (3, "Tibia pada 80–85% kasus; kadang fibula ipsilateral", None), "flat_bone": -5, "spine_body": -5, "small_tubular_hand_foot": -5},
    "longitudinal": {"diaphysis": 3, "metadiaphysis": 1, "metaphysis": -2, "epiphysis_apophysis": -5},
    "transverse": {"cortical": (3, "Korteks anterior tibia", None), "eccentric": 1, "central": -2, "juxtacortical_surface": -2},
    "density": {"mixed": 3, "lytic": 1, "sclerotic": 1},
    "margin_lodwick": {"IA": 2, "IB": 1, "IC": 0, "II": -5, "III": -5},
    "cortex": {"expansion_shell": (2, "Ekspansi dan bowing anterior tibia", None), "intact": 1, "focal_breach": 0, "destruction": -2},
    "soft_tissue_mass": {"present": (0, "Komponen jaringan lunak mengarah ke adamantinoma, bukan OFD", None)},
    "periosteal": {"none": 1, "solid_thin": 1, "spiculated": -5, "codman": -2},
    "matrix": {"none": 1, "ground_glass": 1, "osteoid": -2, "chondroid": -5},
  }),
  pitfalls_id=["Radiograf tidak dapat membedakan OFD dari adamantinoma secara andal; usia >20 tahun, nyeri, destruksi korteks, dan komponen jaringan lunak mendukung adamantinoma.", "Fibrous dysplasia tibia biasanya intrameduler sentral, bukan kortikal anterior."])

E(id="desmoplastic_fibroma", name_en="Desmoplastic fibroma of bone", name_id="Fibroma desmoplastik tulang",
  who_group="fibrogenic", behaviour="intermediate_locally_aggressive",
  definition_id="Padanan intraoseus fibromatosis desmoid; tumor fibrosa agresif lokal yang langka pada dewasa muda, tampak litik ekspansil dengan pseudotrabekulasi kasar.",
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
  pitfalls_id=["Sinyal rendah pada T2 (kolagen) membantu di MRI.", "Banding: GCTB, ABC, fibrosarkoma, fibrous dysplasia."])

# ---------------------------------------------------------------- haematopoietic
E(id="primary_bone_lymphoma", name_en="Primary lymphoma of bone", name_id="Limfoma tulang primer",
  who_group="haematopoietic", behaviour="malignant",
  definition_id="Limfoma non-Hodgkin (umumnya sel B besar difus) yang berasal dari tulang; lesi permeatif pada dewasa paruh baya dengan massa jaringan lunak besar yang tidak proporsional terhadap destruksi korteks.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 3},
    "bone_class": {"long_bone": (2, "Femur tersering", None), "flat_bone": 2, "spine_body": 2, "sacrum": 1},
    "longitudinal": {"diaphysis": 2, "metadiaphysis": 2, "metaphysis": 2, "epiphysis_apophysis": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": 1, "sclerotic": (1, "Pola sklerotik/campuran dapat dijumpai", None)},
    "margin_lodwick": {"IA": -5, "IB": -2, "IC": 1, "II": 3, "III": 3},
    "cortex": {"intact": (2, "Korteks relatif utuh meski massa besar: pertumbuhan melalui kanal Havers", None), "focal_breach": 1, "destruction": 1, "expansion_shell": -5},
    "soft_tissue_mass": {"present": 3, "absent": -2},
    "periosteal": {"none": 1, "lamellated": 1, "solid_thin": 0, "spiculated": 0, "codman": 0, "shell": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": 1},
  }),
  rules=[
    {"id": "lymphoma_soft_tissue_without_destruction", "when": {"soft_tissue_mass": ["present"], "cortex": ["intact", "focal_breach"]}, "weight": 2,
     "note_id": "Massa jaringan lunak besar tanpa destruksi korteks nyata: pola tumor sel bulat kecil", "source_ids": ["S-01"]},
  ],
  pitfalls_id=["Radiograf dapat hampir normal meski MRI menunjukkan penggantian sumsum luas.", "Banding pada dewasa: metastasis, mieloma, Ewing dewasa."])

# ---------------------------------------------------------------- non-neoplastic
E(id="bone_infarct", name_en="Medullary bone infarct", name_id="Infark tulang meduler",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Nekrosis iskemik sumsum metafisis/diafisis; pada fase matur tampak sebagai area campuran dengan tepi sklerotik serpiginosa, tanpa ekspansi atau scalloping; sering multipel pada steroid, sickle cell, atau penyakit Caisson.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"long_bone": (3, "Femur distal, tibia proksimal, humerus proksimal", None), "flat_bone": (-2, "Infark meduler jarang di tulang pipih", None), "spine_body": -2},
    "longitudinal": {"metaphysis": 3, "metadiaphysis": 2, "diaphysis": 1, "epiphysis_apophysis": (-2, "Nekrosis epifisis adalah osteonekrosis/AVN, bukan infark meduler", None)},
    "transverse": {"central": 3, "eccentric": -2, "cortical": -5, "juxtacortical_surface": -5},
    "density": {"mixed": 2, "sclerotic": (2, "Fase lanjut: sklerosis serpiginosa heterogen", None), "lytic": 0},
    "margin_lodwick": {"IA": (2, "Tepi sklerotik serpiginosa, bukan lobulated", None), "IB": 0, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 3, "endosteal_scalloping": (-2, "Infark tidak men-scallop korteks; ini membedakannya dari enkondroma", None), "expansion_shell": -5, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -2, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 1, "chondroid": (0, "Kalsifikasi infark dapat meniru matriks kondroid; pola serpiginosa perifer adalah kuncinya", None), "osteoid": -2, "ground_glass": -2},
    "multiplicity": {"multiple": (2, "Multipel: steroid, sickle cell, penyakit Caisson, pankreatitis", None)},
  }),
  pitfalls_id=["Enkondroma adalah mimic terpenting; infark tidak menimbulkan scalloping endosteal dan memiliki tepi serpiginosa.", "Transformasi sarkoma pada infark sangat jarang tetapi dilaporkan."])

E(id="paget_disease", name_en="Paget disease of bone", name_id="Penyakit Paget tulang",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Gangguan remodeling tulang pada usia lanjut dengan fase litik, campuran, dan sklerotik; tulang membesar dengan korteks menebal dan trabekula kasar; pada tulang panjang dimulai subartikular dan maju sebagai front berbentuk api.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -5, "10-19": -5, "20-39": -2, "40-59": 2, "60+": 3},
    "bone_class": {"flat_bone": (3, "Pelvis: penebalan garis iliopektineal", None), "spine_body": (3, "Vertebra 'picture frame'", None), "long_bone": (2, "Femur dan tibia; bowing", None), "craniofacial": (2, "Osteoporosis circumscripta → cotton wool", None), "sacrum": 1},
    "longitudinal": {"epiphysis_apophysis": (2, "Dimulai di ujung subartikular tulang panjang", None), "metaphysis": 1, "diaphysis": (1, "Front litik berbentuk api (flame-shaped) maju ke diafisis", None), "metadiaphysis": 1},
    "transverse": {"central": 2, "cortical": 1, "eccentric": -2, "juxtacortical_surface": -5},
    "density": {"mixed": 3, "sclerotic": 2, "lytic": 1},
    "margin_lodwick": {"IB": (1, "Front litik tegas berbentuk baji/api pada fase litik", None), "IA": 0, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": (1, "Korteks menebal dengan tulang membesar — fitur kunci", None), "expansion_shell": (1, "Pembesaran tulang, bukan ekspansi kistik", None), "destruction": (-2, "Destruksi baru atau massa: curigai sarkoma Paget", None)},
    "soft_tissue_mass": {"present": -2},
    "periosteal": {"none": 2, "spiculated": -5, "codman": -5, "lamellated": -5},
    "matrix": {"none": 1, "osteoid": -2, "chondroid": -5, "ground_glass": -2},
    "multiplicity": {"multiple": (2, "Poliostotik pada sebagian besar kasus", None)},
  }),
  pitfalls_id=["Fase litik murni (osteoporosis circumscripta, front api) dapat meniru keganasan; pembesaran tulang dan penebalan korteks membedakannya.", "Metastasis blastik dan limfoma adalah banding fase sklerotik."])

E(id="brown_tumour", name_en="Brown tumour of hyperparathyroidism", name_id="Brown tumor hiperparatiroidisme",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Lesi reparatif kaya sel raksasa akibat hiperparatiroidisme (primer atau sekunder pada gagal ginjal); lesi litik ekspansil berbatas tegas, sering multipel, dengan tanda resorpsi subperiosteal di tempat lain.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"flat_bone": (2, "Pelvis, iga", None), "long_bone": 1, "craniofacial": (1, "Mandibula", None), "small_tubular_hand_foot": (1, "Cari resorpsi subperiosteal falang radial", None), "spine_body": 0},
    "longitudinal": {"metaphysis": 1, "diaphysis": 1, "metadiaphysis": 1, "epiphysis_apophysis": 0},
    "transverse": {"central": 1, "eccentric": 1, "cortical": 1, "juxtacortical_surface": -5},
    "density": {"lytic": 3, "mixed": 0, "sclerotic": (-2, "Sklerosis hanya setelah terapi hiperparatiroidisme", None)},
    "margin_lodwick": {"IB": 2, "IA": 1, "IC": -2, "II": -5, "III": -5},
    "cortex": {"expansion_shell": 2, "intact": 1, "endosteal_scalloping": 1, "focal_breach": (0, "Terputus fokal lazim pada fraktur patologis", None), "destruction": (-2, "Destruksi luas dapat tampak pada fraktur patologis melalui lesi", None)},
    "soft_tissue_mass": {"present": (-2, "Komponen jaringan lunak dapat muncul pada fraktur patologis melalui lesi", None)},
    "periosteal": {"none": 2, "shell": 1, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 3, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": (3, "Multipel pada pasien dengan osteodistrofi renal / hiperparatiroidisme", None)},
  }),
  pitfalls_id=["Secara histologis dan radiologis tidak dapat dibedakan dari GCTB tanpa konteks biokimia (kalsium, PTH).", "Cari resorpsi subperiosteal, 'rugger jersey spine', dan 'salt-and-pepper skull'."])

E(id="enostosis", name_en="Enostosis (bone island)", name_id="Enostosis (bone island)",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Fokus tulang kompak matur di dalam tulang spongiosa; lesi sklerotik homogen kecil dengan tepi berserabut (thorny radiation) yang menyatu dengan trabekula sekitar; temuan insidental tersering di antara lesi sklerotik.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 0, "10-19": 1, "20-39": 2, "40-59": 2, "60+": 2},
    "bone_class": {"flat_bone": (2, "Pelvis", None), "long_bone": (2, "Femur proksimal", None), "spine_body": 2, "sacrum": 1, "small_tubular_hand_foot": 1},
    "longitudinal": {"epiphysis_apophysis": 1, "metaphysis": 2, "metadiaphysis": 1, "diaphysis": 0},
    "transverse": {"central": 2, "eccentric": 1, "cortical": -2, "juxtacortical_surface": -5},
    "density": {"sclerotic": (3, "Sklerotik homogen, setara densitas korteks", None), "mixed": -5, "lytic": -5},
    "cortex": {"intact": 3, "destruction": -5, "expansion_shell": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "solid_thin": -5, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": (2, "Bukan matriks tumor: tulang kompak homogen dengan tepi berserabut", None), "osteoid": -2, "chondroid": -5, "ground_glass": -5},
    "size_cm": {"<2": 2, "2-5": (0, "Giant bone island >2 cm dilaporkan; pertumbuhan >25% dalam 6 bulan perlu evaluasi", None), ">5": -2},
    "multiplicity": {"multiple": (1, "Multipel periartikular: osteopoikilosis", None)},
    "clinical_flags": {"known_primary_malignancy": (-2, "Dengan riwayat keganasan, metastasis sklerotik harus disingkirkan (ambang atenuasi CT, sidik tulang)", None)},
  }),
  pitfalls_id=["Metastasis sklerotik (prostat, payudara) adalah banding utama; rerata atenuasi CT >885 HU mendukung enostosis (S-01).", "Osteoid osteoma dan osteoma terletak di korteks/permukaan, bukan spongiosa."])

E(id="stress_fracture", name_en="Stress / insufficiency fracture", name_id="Fraktur stres / insufisiensi",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Fraktur akibat beban berulang pada tulang normal (fatigue) atau beban normal pada tulang lemah (insufficiency); pada radiograf tampak garis lusen kortikal tegak lurus dengan sklerosis dan periosteal solid yang dapat meniru tumor.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 1, "10-19": 2, "20-39": 2, "40-59": 1, "60+": (2, "Insufisiensi pada osteoporosis", None)},
    "bone_class": {"long_bone": (3, "Tibia, femur, metatarsal", None), "sacrum": (2, "Fraktur insufisiensi sakrum pada lansia", None), "spine_posterior": (1, "Spondilolisis pars", None), "flat_bone": 1, "small_tubular_hand_foot": 2},
    "longitudinal": {"diaphysis": 2, "metaphysis": 2, "metadiaphysis": 2, "epiphysis_apophysis": 0},
    "transverse": {"cortical": 3, "central": 1, "eccentric": 0, "juxtacortical_surface": 0},
    "density": {"sclerotic": (2, "Pita sklerotik tegak lurus terhadap trabekula", None), "mixed": 1, "lytic": (0, "Garis lusen tipis di korteks", None)},
    "margin_lodwick": {"IA": 0, "IC": -2, "II": -5, "III": -5},
    "cortex": {"intact": 1, "focal_breach": (1, "Garis fraktur kortikal", None), "destruction": -5, "expansion_shell": -5},
    "soft_tissue_mass": {"present": -5, "absent": 1},
    "periosteal": {"solid_thin": (3, "Periosteal solid/fusiform di sekitar garis fraktur", None), "none": 1, "lamellated": 0, "spiculated": -5, "codman": -2},
    "matrix": {"none": 2, "osteoid": -2, "chondroid": -5, "ground_glass": -5},
  }),
  pitfalls_id=["Kalus agresif pada fase penyembuhan dapat meniru osteosarkoma; garis fraktur linier dan riwayat beban adalah kunci.", "Pada pasien kanker, fraktur insufisiensi vs fraktur patologis memerlukan MRI."])

E(id="skeletal_tuberculosis", name_en="Skeletal tuberculosis", name_id="Tuberkulosis tulang",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Infeksi granulomatosa kronik tulang, tersering spondilitis (Pott) dengan keterlibatan paradiskal dan abses dingin; di tulang panjang destruksi litik yang melintasi fisis dengan sklerosis reaktif dan reaksi periosteal yang mencolok sedikit. Penting di wilayah endemik.",
  source_ids=["S-01", "S-10"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": 1, "10-19": 1, "20-39": 2, "40-59": 2, "60+": 1},
    "bone_class": {"spine_body": (2, "Spondilitis TB: korpus berdekatan dengan destruksi diskus dan abses paravertebral", None), "long_bone": 1, "small_tubular_hand_foot": (1, "Dactylitis TB (spina ventosa) pada anak", None), "flat_bone": 1, "sacrum": 1},
    "longitudinal": {"epiphysis_apophysis": (2, "Dapat melintasi fisis seperti abses Brodie", None), "metaphysis": 2, "diaphysis": 0},
    "transverse": {"central": 2, "eccentric": 1, "cortical": -2, "juxtacortical_surface": -2},
    "density": {"lytic": (2, "Destruksi dengan sedikit sklerosis reaktif", None), "mixed": (1, "Bentuk kronik dapat campuran dengan sklerosis", None), "sclerotic": -2},
    "margin_lodwick": {"IB": 1, "IC": 2, "II": 1, "III": 0, "IA": (1, "TB kronik dapat berbatas sklerotik dan meniru abses Brodie", None)},
    "cortex": {"destruction": 2, "focal_breach": 1, "intact": 0, "expansion_shell": (1, "Spina ventosa: ekspansi diafisis tulang tubular kecil", None)},
    "soft_tissue_mass": {"present": (1, "Abses dingin, kadang berkalsifikasi, tidak proporsional dengan nyeri/tanda radang", None)},
    "periosteal": {"none": (2, "Reaksi periosteal yang minimal adalah ciri pembeda dari osteomielitis piogenik", None), "present_unspecified": (0, "Reaksi periosteal ringan dapat dijumpai pada TB tulang panjang", None), "solid_thin": 0, "lamellated": -2, "spiculated": -5, "codman": -2},
    "matrix": {"none": 2, "osteoid": -5, "chondroid": -5, "ground_glass": -5},
    "multiplicity": {"multiple": 1},
    "clinical_flags": {"fever_or_infection_signs": 2},
  }),
  pitfalls_id=["Spondilitis TB vs metastasis: TB melibatkan diskus dan dua korpus berdekatan dengan abses paravertebral; metastasis biasanya menyisakan diskus.", "Di tulang panjang, dapat meniru Ewing, LCH, dan osteomielitis piogenik."])

E(id="intraosseous_ganglion_geode", name_en="Intraosseous ganglion / subchondral cyst (geode)", name_id="Ganglion intraoseus / kista subkondral (geode)",
  who_group="non_neoplastic_or_secondary", behaviour="non_neoplastic",
  definition_id="Lesi kistik subkondral berbatas sklerotik pada dewasa: ganglion intraoseus (tanpa artropati) atau geode (pada osteoartritis, artritis reumatoid, CPPD, osteonekrosis); lesi epifisis jinak tersering pada dewasa.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -5, "10-19": -2, "20-39": 1, "40-59": 2, "60+": 2},
    "bone_class": {"long_bone": (2, "Di sekitar panggul, lutut, pergelangan kaki, pergelangan tangan", None), "flat_bone": (1, "Asetabulum", None), "small_tubular_hand_foot": 1, "spine_body": -5},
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
  pitfalls_id=["Geode disertai tanda artropati di sendi yang sama; ganglion intraoseus tidak.", "Pada dewasa, GCTB dan clear cell chondrosarcoma adalah banding lesi epifisis yang lebih besar."])

E(id="intraosseous_lipoma", name_en="Intraosseous lipoma", name_id="Lipoma intraoseus",
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Tumor lemak jinak intrameduler, klasik di kalkaneus dan femur proksimal intertrokanter; lesi lusen berbatas sklerotik tipis, sering dengan kalsifikasi distrofik sentral akibat nekrosis lemak.",
  source_ids=["S-01"],
  feature_weights=W(["S-01"], {
    "age_group": {"0-9": -2, "10-19": 0, "20-39": 1, "40-59": 3, "60+": 1},
    "bone_class": {"calcaneus": (3, "Kalkaneus: banding klasik lesi lusen berbatas tegas", None), "long_bone": (2, "Femur proksimal intertrokanter", None), "flat_bone": 0, "spine_body": -2},
    "longitudinal": {"metaphysis": 2, "metadiaphysis": 1, "diaphysis": 0, "epiphysis_apophysis": -2, "not_applicable": 0},
    "transverse": {"central": 2, "eccentric": 0, "cortical": (-2, "Varian intrakortikal dilaporkan", None), "juxtacortical_surface": -5},
    "density": {"lytic": 2, "mixed": (1, "Kalsifikasi sentral di dalam lesi lusen", None), "sclerotic": -2},
    "margin_lodwick": {"IA": 3, "IB": 1, "IC": -5, "II": -5, "III": -5},
    "cortex": {"intact": 2, "expansion_shell": 0, "destruction": -5},
    "soft_tissue_mass": {"present": -5},
    "periosteal": {"none": 3, "lamellated": -5, "spiculated": -5, "codman": -5},
    "matrix": {"none": 1, "osteoid": (0, "Kalsifikasi distrofik sentral bukan matriks osteoid tumor, tetapi dapat tampak serupa", None), "chondroid": -2, "ground_glass": -2},
  }),
  pitfalls_id=["Kista simpel kalkaneus dan pseudocyst (penipisan trabekula segitiga Ward) adalah banding utama.", "CT/MRI mengonfirmasi lemak."])

E(id="bpop_nora_lesion", name_en="Bizarre parosteal osteochondromatous proliferation (Nora lesion)", name_id="Proliferasi osteokondromatosa parosteal bizar (lesi Nora)", aliases=["BPOP"],
  who_group="other_mesenchymal", behaviour="benign",
  definition_id="Proliferasi osteokartilaginosa reaktif di permukaan tulang, klasik di tulang tubular tangan dan kaki pada dewasa muda; massa termineralisasi menempel pada korteks tanpa kontinuitas korteks–meduler dan dengan korteks induk yang utuh.",
  source_ids=["S-01", "S-25"],
  feature_weights=W(["S-01", "S-25"], {
    "age_group": {"0-9": 0, "10-19": 1, "20-39": 3, "40-59": 1, "60+": -2},
    "bone_class": {"small_tubular_hand_foot": 3, "long_bone": 1, "flat_bone": -5, "spine_body": -5},
    "longitudinal": {"diaphysis": 1, "metaphysis": 1, "not_applicable": 0},
    "transverse": {"juxtacortical_surface": 3, "central": -5, "eccentric": -5, "cortical": -5},
    "density": {"sclerotic": 2, "mixed": 1, "lytic": -5},
    "cortex": {"intact": (2, "Korteks induk utuh; tidak ada kontinuitas meduler (beda dengan osteokondroma)", None), "destruction": -5},
    "soft_tissue_mass": {"present": 0, "absent": 0},
    "periosteal": {"none": 1, "spiculated": -2, "codman": -5},
    "matrix": {"osteoid": 1, "chondroid": 1, "none": 0, "ground_glass": -5},
    "size_cm": {"<2": 1, "2-5": 1, ">5": -2},
  }),
  pitfalls_id=["Parosteal osteosarkoma: lebih besar, di tulang panjang, dengan string sign.", "Osteokondroma: kontinuitas korteks dan meduler dengan tulang induk."])

# ---------------------------------------------------------------- write
for e in ENTITIES:
    e.setdefault("rules", []); e.setdefault("aliases", []); e.setdefault("pitfalls_id", [])
    finalize(e)
    (OUT / f"{e['id']}.json").write_text(json.dumps(e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(ENTITIES)} batch-2 entities to {OUT}")
