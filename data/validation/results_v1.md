# Validasi internal v1 — laporan kasus open access

Kasus: **31** (31 dengan diagnosis dalam basis pengetahuan). Bobot KB saat uji: lihat CHANGELOG.

| Metrik | Nilai |
|---|---|
| Top-1 | 18/31 (58%) |
| Top-3 | 26/31 (84%) |
| Top-5 | 27/31 (87%) |
| Disingkirkan oleh hard constraint | 0/31 |


## Hasil per kasus

| Kasus | Diagnosis histopatologi | Fitur diisi | Peringkat | Skor | Top-3 KB | Sumber |
|---|---|---|---|---|---|---|
| V1-01 | Conventional (high-grade central) osteosarcoma (F, 15 th) | 8 | **1** | 15 | Conventional +15; Telangiectatic osteosarcoma +11; Osteoblastoma +9 | PMC13552081 · CC BY-NC-SA 4.0 (journal default; no licence field in PubMed/PMC metadata) |
| V1-02 | Telangiectatic osteosarcoma (F, 6 th) | 9 | 4 | 10 | Ewing sarcoma +14; Langerhans cell histiocytosis +13; Osteomyelitis +10 | PMC9009463 · CC BY-NC-SA 4.0 (journal default; no licence field in PubMed/PMC metadata) |
| V1-03 | Parosteal osteosarcoma (F, 47 th) | 10 | **1** | 9 | Parosteal osteosarcoma +9; Bone metastasis +7; Conventional +5 | PMC6336584 · CC BY-NC-ND 4.0 |
| V1-04 | Periosteal osteosarcoma (F, 16 th) | 9 | **1** | 17 | Periosteal osteosarcoma +17; Ewing sarcoma +12; Conventional +10 | PMC4474449 · CC BY 4.0 |
| V1-05 | Ewing sarcoma (F, 13 th) | 7 | **1** | 12 | Ewing sarcoma +12; Langerhans cell histiocytosis +10; Conventional +9 | PMC8147899 · CC BY-NC-ND 4.0 |
| V1-06 | Primary lymphoma of bone (M, 83 th) | 9 | 2 | 15 | Bone metastasis +16; Primary lymphoma of bone +15; Central chondrosarcoma +11 | PMC10061010 · CC BY 4.0 (Frontiers standard licence; no licence field in PubMed/PMC metadata) |
| V1-07 | Giant cell tumour of bone (F, 26 th) | 9 | **1** | 17 | Giant cell tumour of bone +17; Skeletal tuberculosis +13; Osteomyelitis +11 | PMC13674681 · CC BY 4.0 (Cureus standard licence; not returned by get_copyright_status) |
| V1-08 | Aneurysmal bone cyst (M, 12 th) | 6 | 2 | 12 | Chondromyxoid fibroma +13; Aneurysmal bone cyst +12; Non-ossifying fibroma / fibrous cortical defect +12 | PMC7933631 · CC BY-NC-SA 4.0 (JOCR standard licence; not returned by get_copyright_status) |
| V1-09 | Chondroblastoma (M, 16 th) | 9 | **1** | 15 | Chondroblastoma +15; Intraosseous ganglion / subchondral cyst +14; Giant cell tumour of bone +13 | PMC4274911 · CC BY 3.0 |
| V1-10 | Chondromyxoid fibroma (F, 24 th) | 9 | **1** | 13 | Chondromyxoid fibroma +13; Osteomyelitis +13; Non-ossifying fibroma / fibrous cortical defect +12 | PMC13473768 · CC BY-NC 4.0 (SAGE Rare Tumors standard licence; not returned by get_copyright_status) |
| V1-11 | Non-ossifying fibroma / fibrous cortical defect (M, 11 th) | 10 | 2 | 16 | Simple +17; Non-ossifying fibroma / fibrous cortical defect +16; Aneurysmal bone cyst +15 | PMC13183785 · Creative Commons (Wiley Clinical Case Reports OA; exact CC variant not returned by get_copyright_status) |
| V1-12 | Simple (unicameral) bone cyst (F, 14 th) | 10 | **1** | 21 | Simple +21; Aneurysmal bone cyst +18; Fibrous dysplasia +17 | PMC12538720 · CC BY 4.0 (BMC standard licence; not returned by get_copyright_status) |
| V1-13 | Enchondroma (F, 46 th) | 12 | 2 | 13 | Chondromyxoid fibroma +15; Enchondroma +13; Fibrous dysplasia +13 | PMC11410064 · CC BY 4.0 (Cureus publisher default; not returned by get_copyright_status) |
| V1-14 | Central chondrosarcoma (incl. atypical cartilaginous tumour / grade 1) (M, 62 th) | 10 | **1** | 13 | Central chondrosarcoma +13; Enchondroma +12; Medullary bone infarct +10 | PMC9744418 · CC BY 4.0 (Cureus publisher default; not returned by get_copyright_status) |
| V1-15 | Clear cell chondrosarcoma (M, 52 th) | 9 | 2 | 12 | Giant cell tumour of bone +17; Clear cell chondrosarcoma +12; Central chondrosarcoma +11 | PMC9510032 · CC BY 4.0 (Cureus publisher default; not returned by get_copyright_status) |
| V1-16 | Osteochondroma (M, 37 th) | 8 | **1** | 13 | Osteochondroma +13; Stress / insufficiency fracture +9; Osteoid osteoma +8 | PMC12159614 · CC BY-NC-SA 4.0 (JOCR publisher default; not returned by get_copyright_status) |
| V1-17 | Periosteal (juxtacortical) chondroma (M, 17 th) | 8 | 3 | 7 | Periosteal osteosarcoma +11; Osteomyelitis +8; Periosteal +7 | PMC4251843 · CC BY 4.0 |
| V1-18 | Bizarre parosteal osteochondromatous proliferation (Nora lesion) (M, 35 th) | 9 | **1** | 12 | Bizarre parosteal osteochondromatous proliferation +12; Osteochondroma +8; Parosteal osteosarcoma +8 | PMC10784761 · CC BY 4.0 (Cureus publisher default; not returned by get_copyright_status) |
| V1-19 | Osteoid osteoma (M, 22 th) | 10 | **1** | 20 | Osteoid osteoma +20; Osteofibrous dysplasia – adamantinoma spectrum +12; Stress / insufficiency fracture +12 | PMC10211411 · CC BY-NC-SA 4.0 (journal default) |
| V1-20 | Osteoblastoma (M, 19 th) | 8 | **1** | 10 | Osteoblastoma +10; Osteoid osteoma +7; Intraosseous lipoma +4 | PMC11795071 · CC BY-NC-ND 4.0 (journal default) |
| V1-21 | Fibrous dysplasia (M, 17 th) | 11 | **1** | 17 | Fibrous dysplasia +17; Osteofibrous dysplasia – adamantinoma spectrum +12; Non-ossifying fibroma / fibrous cortical defect +12 | PMC11009832 · CC BY 4.0 (journal default) |
| V1-22 | Osteofibrous dysplasia – adamantinoma spectrum (M, 17 th) | 10 | **1** | 17 | Osteofibrous dysplasia – adamantinoma spectrum +17; Fibrous dysplasia +16; Non-ossifying fibroma / fibrous cortical defect +16 | PMC10772315 · CC BY 4.0 (journal default) |
| V1-23 | Desmoplastic fibroma of bone (F, 16 th) | 9 | 10 | 9 | Simple +14; Aneurysmal bone cyst +12; Chondromyxoid fibroma +12 | PMC11913065 · CC BY 4.0 (journal default) |
| V1-24 | Langerhans cell histiocytosis (eosinophilic granuloma) (M, 8 bulan) | 9 | **1** | 15 | Langerhans cell histiocytosis +15; Osteomyelitis +13; Ewing sarcoma +11 | PMC13162038 · CC BY-NC-SA 4.0 (journal default) |
| V1-25 | Bone metastasis (carcinoma) (F, 70s (exact age not given)) | 8 | 2 | 12 | Primary lymphoma of bone +14; Bone metastasis +12; Central chondrosarcoma +11 | PMC12064254 · CC BY-NC-SA 4.0 (journal standard; not returned by get_copyright_status) |
| V1-26 | Plasma cell myeloma / solitary plasmacytoma of bone (F, 34 th) | 8 | 21 | 7 | Giant cell tumour of bone +13; Clear cell chondrosarcoma +11; Intraosseous ganglion / subchondral cyst +11 | PMC12867924 · CC BY 4.0 (Frontiers standard; not returned by get_copyright_status) |
| V1-27 | Chordoma (F, 63 th) | 10 | **1** | 16 | Chordoma +16; Bone metastasis +13; Central chondrosarcoma +12 | PMC13242908 · CC BY 4.0 (Cureus standard; not returned by get_copyright_status) |
| V1-28 | Osteomyelitis (incl. Brodie abscess) (M, 15 th) | 7 | 3 | 13 | Simple +14; Chondromyxoid fibroma +13; Osteomyelitis +13 | PMC12301156 · CC BY 4.0 (Wiley Clinical Case Reports standard; not returned by get_copyright_status) |
| V1-29 | Skeletal tuberculosis (M, 65 th) | 9 | 7 | 8 | Osteomyelitis +15; Medullary bone infarct +12; Stress / insufficiency fracture +10 | PMC6688143 · CC BY-NC 4.0 |
| V1-31 | Brown tumour of hyperparathyroidism (F, 25 th) | 6 | 15 | 5 | Ewing sarcoma +12; Primary lymphoma of bone +11; Giant cell tumour of bone +10 | PMC6994264 · CC BY-NC-ND 4.0 (IJSCR standard); get_copyright_status returned 'All rights reserved' boilerplate |
| V1-32 | Intraosseous lipoma (M, 52 th) | 8 | **1** | 13 | Intraosseous lipoma +13; Intraosseous ganglion / subchondral cyst +10; Plasma cell myeloma / solitary plasmacytoma of bone +10 | PMC13653146 · CC BY 4.0 (Wiley Clinical Case Reports standard; not returned by get_copyright_status) |

## Kasus dengan peringkat > 1

### V1-02 — Telangiectatic osteosarcoma (peringkat 4)
- Fitur: `{"age_group": "0-9", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "density": "lytic", "margin_lodwick": "IB", "cortex": "focal_breach", "soft_tissue_mass": "present", "size_cm": ">5"}`
- Lima teratas: ewing_sarcoma (+14), langerhans_cell_histiocytosis (+13), osteomyelitis (+10), osteosarcoma_telangiectatic (+10), aneurysmal_bone_cyst (+8)
- Catatan pengode: Presented with pathological fracture after trivial trauma; prior management was splinting only (no tumour-directed therapy before imaging). MRI showed blood-fluid levels and epi-meta-diaphyseal extent; cortical disruption and soft-tissue component are from staging PET-CT. Open biopsy diagnosis of TOS preceded chemotherapy. Age 6 is young for osteosarcoma but imaging pattern (expansile lytic, fluid levels, fracture) is textbook TOS. Periosteal reaction and matrix not described.

### V1-06 — Primary lymphoma of bone (peringkat 2)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "diaphysis", "density": "lytic", "margin_lodwick": "II", "cortex": "destruction", "soft_tissue_mass": "present", "clinical_flags": ["known_primary_malignancy"]}`
- Lima teratas: bone_metastasis (+16), primary_bone_lymphoma (+15), chondrosarcoma_central (+11), plasmacytoma_myeloma (+11), osteomyelitis (+10)
- Catatan pengode: Presented as pathological fracture of the mid-femoral shaft. Main-text radiograph wording is 'moth-eaten' (coded II); the figure legend and CT describe a 'permeative lesion/cortex' (would be III) - margin code is therefore borderline II/III. Figure legend also notes diffuse osteopenia. Soft-tissue mass is from CT. Concurrent untreated prostate cancer (known_primary_malignancy flag) made metastasis the leading pre-biopsy differential; diagnosis by intraoperative reaming biopsy with IHC, staged 1E PB-DLBCL on PET-CT. Size and periosteal reaction not described.

### V1-08 — Aneurysmal bone cyst (peringkat 2)
- Fitur: `{"age_group": "10-19_open", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "density": "lytic", "cortex": "expansion_shell"}`
- Lima teratas: chondromyxoid_fibroma (+13), aneurysmal_bone_cyst (+12), non_ossifying_fibroma (+12), simple_bone_cyst (+12), fibrous_dysplasia (+10)
- Catatan pengode: Primary ABC confirmed by percutaneous needle biopsy before any treatment. Text also states 'significant cortical destruction' when assigning Enneking stage 3; coded expansion_shell from the primary description ('blown out', 'marked expansion and cortical thinning'). Margin, transverse position, periosteal reaction, soft-tissue mass, matrix and size not stated. No pathological fracture.

### V1-11 — Non-ossifying fibroma / fibrous cortical defect (peringkat 2)
- Fitur: `{"age_group": "10-19_open", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "density": "lytic", "margin_lodwick": "IB", "soft_tissue_mass": "absent", "periosteal": "none", "matrix": "none", "size_cm": ">5"}`
- Lima teratas: simple_bone_cyst (+17), non_ossifying_fibroma (+16), aneurysmal_bone_cyst (+15), chondromyxoid_fibroma (+15), langerhans_cell_histiocytosis (+14)
- Catatan pengode: Presented with minimally displaced pathological fracture through the lesion (posteromedial cortex). Sclerotic rim not mentioned, so margin coded IB. Cortex not coded: text mentions 'cortical thinning'/'cortical compromise' and fracture but no code-mappable description; transverse position not stated. Unusually large NOF (11.8 cm), otherwise classic age and site.

### V1-13 — Enchondroma (peringkat 2)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "diaphysis", "transverse": "eccentric", "density": "lytic", "margin_lodwick": "IA", "cortex": "expansion_shell", "soft_tissue_mass": "absent", "periosteal": "none", "matrix": "chondroid", "size_cm": "<2"}`
- Lima teratas: chondromyxoid_fibroma (+15), enchondroma (+13), fibrous_dysplasia (+13), intraosseous_lipoma (+10), non_ossifying_fibroma (+10)
- Catatan pengode: Atypical site (fibular diaphysis), eccentric, age 46. Radiograph: mild cortical thinning without breakthrough; CT additionally showed an undisplaced fracture path through the postero-lateral cortex (minor skiing trauma) - cortex coded expansion_shell from CT, not focal_breach. Body text hedges matrix as 'possible internal calcifications'; abstract states 'internal calcifications'. Diagnosis on resection specimen.

### V1-15 — Clear cell chondrosarcoma (peringkat 2)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "transverse": "eccentric", "density": "lytic", "margin_lodwick": "IB", "cortex": "focal_breach", "size_cm": ">5"}`
- Lima teratas: giant_cell_tumour_of_bone (+17), clear_cell_chondrosarcoma (+12), chondrosarcoma_central (+11), skeletal_tuberculosis (+10), bone_metastasis (+9)
- Catatan pengode: Epiphyseal-metaphyseal lytic lesion of proximal tibia with subarticular extension; CT text also says 'meta-diaphyseal region with subarticular extension'. Margin coded from CT (well-defined, no sclerosis mentioned). Cortex: CT shows expansile lesion with areas of cortical erosion - coded focal_breach; expansion_shell is an alternative reading. Soft-tissue mass, periosteal reaction and matrix not explicitly described - left uncoded. Initial CT-guided biopsy suggested CMF/GCT with myxoid change; final resection histopathology plus IHC confirmed clear cell chondrosarcoma.

### V1-17 — Periosteal (juxtacortical) chondroma (peringkat 3)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "transverse": "juxtacortical_surface", "margin_lodwick": "IA", "soft_tissue_mass": "present", "size_cm": ">5", "cortex": "saucerization"}`
- Lima teratas: osteosarcoma_periosteal (+11), osteomyelitis (+8), periosteal_chondroma (+7), langerhans_cell_histiocytosis (+6), osteoblastoma (+6)
- Catatan pengode: Giant (8.9 cm) periosteal chondroma - size atypical; otherwise classic surface lesion with cortical saucerization and sclerotic rim, no intramedullary invasion on MRI. Cortex left uncoded: 'cortical erosion, saucerization of the underlying cortex' has no exact code in the vocabulary (surface scalloping, not endosteal). Longitudinal left uncoded: only 'distal femur' stated. Matrix left uncoded: CT 'focal calcification' without pattern description. Physeal status not stated. Diagnosis on intralesional resection specimen (no preoperative biopsy). | Recoded 1.2.0: saucerization coded with new value

### V1-23 — Desmoplastic fibroma of bone (peringkat 10)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "density": "lytic", "cortex": "focal_breach", "soft_tissue_mass": "absent", "periosteal": "none", "size_cm": ">5"}`
- Lima teratas: simple_bone_cyst (+14), aneurysmal_bone_cyst (+12), chondromyxoid_fibroma (+12), non_ossifying_fibroma (+11), giant_cell_tumour_of_bone (+10)
- Catatan pengode: Radiograph: expansile lytic distal ulna lesion with cortical thinning and breaches; CT metaphyseal-centred extending to epiphysis and diaphysis (MRI text says 'centered at the distal ulna epiphysis' - metaphysis coded from CT). Margin (Lodwick) not explicitly described for this patient in the case text, left uncoded. 'periosteal: none' coded from 'No aggressive periosteal reactions' - slightly weaker than an explicit 'no periosteal reaction'. Transverse location and matrix not stated. Ulna is a rare site but imaging pattern typical. Cureus articles are CC BY 4.0 by policy; get_copyright_status returned no licence field.

### V1-25 — Bone metastasis (carcinoma) (peringkat 2)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "density": "lytic", "margin_lodwick": "II", "cortex": "destruction", "soft_tissue_mass": "present", "periosteal": "present_unspecified"}`
- Lima teratas: primary_bone_lymphoma (+14), bone_metastasis (+12), chondrosarcoma_central (+11), osteosarcoma_conventional (+11), osteosarcoma_telangiectatic (+11)
- Catatan pengode: Primary (papillary thyroid carcinoma) was occult and found only on metastatic work-up, so known_primary_malignancy flag NOT set. Radiograph text is internally inconsistent: 'moth-eaten appearance' yet 'narrow zone of transition'; coded II per explicit moth-eaten wording. Periosteal reaction present but pattern not specified, so periosteal left uncoded. Lesion involves humeral head and upper shaft (epiphysis to diaphysis) so longitudinal left uncoded. Pathological fracture at head-neck junction on CT. | Recoded 1.2.0: periosteal present_unspecified

### V1-26 — Plasma cell myeloma / solitary plasmacytoma of bone (peringkat 21)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "long_bone", "density": "lytic", "margin_lodwick": "IB", "cortex": "intact", "soft_tissue_mass": "absent", "periosteal": "none"}`
- Lima teratas: giant_cell_tumour_of_bone (+13), clear_cell_chondrosarcoma (+11), intraosseous_ganglion_geode (+11), simple_bone_cyst (+11), bone_infarct (+10)
- Catatan pengode: Solitary bone plasmacytoma in an appendicular bone of a young adult; bone marrow, SPEP and Bence-Jones negative. Margin IB relies partly on the authors' statement that this case matches the literature pattern (well-defined, no sclerotic rim); the figure legend itself only states 'no sclerotic rims'. Longitudinal site stated only as 'proximal end'/'upper tibia' without metaphysis/epiphysis wording, so left uncoded. Later local soft-tissue recurrence after surgery not coded (post-treatment).

### V1-28 — Osteomyelitis (incl. Brodie abscess) (peringkat 3)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "density": "lytic", "margin_lodwick": "IA", "cortex": "focal_breach"}`
- Lima teratas: simple_bone_cyst (+14), chondromyxoid_fibroma (+13), osteomyelitis (+13), aneurysmal_bone_cyst (+12), non_ossifying_fibroma (+12)
- Catatan pengode: Subacute osteomyelitis (Brodie abscess) confirmed microbiologically (Klebsiella on intraoperative culture); MRI penumbra sign. Patient afebrile (99.1 F), ESR/CRP only slightly raised, so fever_or_infection_signs flag NOT set. Lesion straddles the epiphyseal/metaphyseal junction (figure: 'extending to epiphysis'); coded metaphysis as the main site. Physeal status not stated -> 10-19_unknown. Periosteal reaction and soft-tissue mass not mentioned, left uncoded.

### V1-29 — Skeletal tuberculosis (peringkat 7)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "transverse": "central", "density": "mixed", "margin_lodwick": "IA", "clinical_flags": ["fever_or_infection_signs"], "periosteal": "present_unspecified"}`
- Lima teratas: osteomyelitis (+15), bone_infarct (+12), stress_fracture (+10), chondrosarcoma_central (+9), fibrous_dysplasia (+9)
- Catatan pengode: Chronic (12-year) tibial infection with sinus tract and prior antibiotic courses; imaging read as Brodie abscess before TB was proven by histology + PCR + culture. No systemic fever ('No fever was detected'), flag set on the basis of local infection signs (sinus, local warmth). Cortex described as thickened with irregular contour (no vocabulary match) and periosteal reaction present but pattern unspecified, so both left uncoded. 'Multifocal radiolucent areas' are within one bone; multiplicity coded solitary (one bone involved). | Recoded 1.2.0: periosteal present_unspecified

### V1-31 — Brown tumour of hyperparathyroidism (peringkat 15)
- Fitur: `{"age_group": "20-39", "multiplicity": "multiple", "bone_class": "long_bone", "density": "lytic", "cortex": "focal_breach", "soft_tissue_mass": "present"}`
- Lima teratas: ewing_sarcoma (+12), primary_bone_lymphoma (+11), giant_cell_tumour_of_bone (+10), osteosarcoma_telangiectatic (+9), chondrosarcoma_central (+8)
- Catatan pengode: Index lesion = distal humerus with pathological fracture; biopsy giant-cell-rich lesion with PTH 532 pg/mL, Ca 10.6 mg/dL, sestamibi-positive parathyroid adenoma -> brown tumour. Radiograph: expansile osteolytic lesions with cortical thinning (expansion_shell pattern) but MRI shows cortical break with soft-tissue extension, probably at the fracture; coded the more advanced cortex finding. Margin 'well-defined' is from MRI only, so margin_lodwick left uncoded. Licence: PubMed copyright line is Elsevier boilerplate; IJSCR articles are normally CC BY-NC-ND 4.0 - confirm on the PMC page. CC BY alternative with weaker radiograph text: PMID 35287634 / PMC8919606 (BMC Endocr Disord 2022, 44M proximal humerus).

