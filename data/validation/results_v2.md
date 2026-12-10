# Validasi internal v2 — laporan kasus open access

Kasus: **74** (74 dengan diagnosis dalam basis pengetahuan). Bobot KB saat uji: lihat CHANGELOG.

| Metrik | Nilai |
|---|---|
| Top-1 | 33/74 (45%) |
| Top-3 | 52/74 (70%) |
| Top-5 | 56/74 (76%) |
| Disingkirkan oleh hard constraint | 2/74 |


## Hasil per kasus

| Kasus | Diagnosis histopatologi | Fitur diisi | Peringkat | Skor | Top-3 KB | Sumber |
|---|---|---|---|---|---|---|
| V2-01 | Conventional (high-grade central) osteosarcoma (M, 11 th) | 9 | **1** | 20 | Conventional +20; Telangiectatic osteosarcoma +14; Ewing sarcoma +11 | PMC12510056 · Not stated in PubMed/PMC metadata (PubMed: Copyright 2025 The Authors, published by Elsevier Ltd, all rights reserved); journal default is CC BY-NC-ND 4.0 |
| V2-02 | Conventional (high-grade central) osteosarcoma (F, 14 th) | 6 | 7 | 9 | Ewing sarcoma +17; Langerhans cell histiocytosis +12; Telangiectatic osteosarcoma +11 | PMC12447880 · Not stated in PubMed/PMC metadata (PubMed: Copyright 2025 The Authors, published by Elsevier Ltd, all rights reserved); journal default is CC BY-NC-ND 4.0 |
| V2-03 | Telangiectatic osteosarcoma (M, 18 th) | 8 | 3 | 12 | Giant cell tumour of bone +15; Aneurysmal bone cyst +14; Telangiectatic osteosarcoma +12 | PMC2769378 · CC BY 3.0 |
| V2-04 | Telangiectatic osteosarcoma (F, 33 th) | 5 | 11 | 5 | Aneurysmal bone cyst +8; Central chondrosarcoma +8; Desmoplastic fibroma of bone +8 | PMC11337752 · Not stated in PubMed/PMC metadata (PubMed: 2024 The Author(s)); journal default is CC BY 4.0 |
| V2-05 | Ewing sarcoma (M, 29 th) | 7 | **1** | 14 | Ewing sarcoma +14; Primary lymphoma of bone +12; Central chondrosarcoma +10 | PMC13552074 · Not stated in PubMed/PMC metadata (PubMed: Copyright 2026 Indian Orthopaedic Research Group); journal default is CC BY-NC-SA 4.0 |
| V2-06 | Ewing sarcoma (M, 4 th) | 6 | **1** | 11 | Ewing sarcoma +11; Langerhans cell histiocytosis +8; Osteomyelitis +7 | PMC13552156 · Not stated in PubMed/PMC metadata (PubMed: Copyright 2026 Indian Orthopaedic Research Group); journal default is CC BY-NC-SA 4.0 |
| V2-07 | Primary lymphoma of bone (M, 44 th) | 7 | 2 | 12 | Bone metastasis +12; Primary lymphoma of bone +12; Central chondrosarcoma +11 | PMC4984831 · CC BY-NC 3.0 |
| V2-08 | Primary lymphoma of bone (M, 23 th) | 7 | 5 | 11 | Ewing sarcoma +13; Telangiectatic osteosarcoma +12; Central chondrosarcoma +11 | PMC13375255 · Not stated in PubMed/PMC metadata (PubMed: Copyright 2026, Derkaoui et al.); journal default is CC BY 4.0 |
| V2-09 | Parosteal osteosarcoma (M, 34 th) | 7 | **1** | 12 | Parosteal osteosarcoma +12; Osteochondroma +10; Osteoid osteoma +10 | PMC2570438 · CC BY 3.0 |
| V2-10 | Parosteal osteosarcoma (F, 34 th) | 8 | **1** | 13 | Parosteal osteosarcoma +13; Osteochondroma +11; Osteoid osteoma +11 | PMC6231114 · CC BY-NC-ND 4.0 |
| V2-11 | Periosteal osteosarcoma (F, 48 th) | 10 | **1** | 10 | Periosteal osteosarcoma +10; Bone metastasis +7; Central chondrosarcoma +7 | PMC10308969 · not returned by API (JOCR; © Indian Orthopaedic Research Group; journal normally CC BY-NC-SA 4.0 - verify) |
| V2-12 | Periosteal osteosarcoma (F, 10 th) | 10 | **1** | 14 | Periosteal osteosarcoma +14; Periosteal +9; Ewing sarcoma +8 | PMC6351107 · CC BY 3.0 |
| V2-13 | Periosteal (juxtacortical) chondroma (M, 18 th) | 9 | **1** | 13 | Periosteal +13; Osteoid osteoma +11; Osteochondroma +10 | PMC6159157 · CC BY 4.0 |
| V2-14 | Periosteal (juxtacortical) chondroma (M, 12 th) | 10 | **1** | 10 | Periosteal +10; Periosteal osteosarcoma +8; Bizarre parosteal osteochondromatous proliferation +6 | PMC3978408 · CC BY 3.0 |
| V2-15 | Bizarre parosteal osteochondromatous proliferation (Nora lesion) (M, 23 th) | 10 | — (disingkirkan: transverse=juxtacortical_continuous) | 3 | Osteochondroma +7; Osteoblastoma +6; Osteoid osteoma +6 | PMC10898689 · not returned by API (JOCR; © Indian Orthopaedic Research Group; journal normally CC BY-NC-SA 4.0 - verify) |
| V2-16 | Bizarre parosteal osteochondromatous proliferation (Nora lesion) (F, 35 th) | 10 | **1** | 11 | Bizarre parosteal osteochondromatous proliferation +11; Parosteal osteosarcoma +10; Osteoblastoma +6 | PMC8180324 · not returned by API (JOCR; © Indian Orthopaedic Research Group; journal normally CC BY-NC-SA 4.0 - verify) |
| V2-17 | Giant cell tumour of bone (M, 52 th) | 10 | **1** | 18 | Giant cell tumour of bone +18; Intraosseous ganglion / subchondral cyst +17; Clear cell chondrosarcoma +15 | PMC13552019 · CC BY-NC-SA 4.0 (JOCR standard licence; API returned copyright © 2026 Indian Orthopaedic Research Group, licence type null) |
| V2-18 | Giant cell tumour of bone (M, 23 th) | 10 | **1** | 17 | Giant cell tumour of bone +17; Skeletal tuberculosis +15; Central chondrosarcoma +11 | PMC13499594 · CC BY 4.0 (Cureus standard licence; API returned copyright © 2026 Singh et al., licence type null) |
| V2-19 | Aneurysmal bone cyst (F, 12 th) | 9 | **1** | 19 | Aneurysmal bone cyst +19; Simple +19; Non-ossifying fibroma / fibrous cortical defect +15 | PMC13256405 · CC BY 4.0 |
| V2-20 | Aneurysmal bone cyst (M, 23 th) | 7 | 3 | 9 | Giant cell tumour of bone +11; Simple +10; Aneurysmal bone cyst +9 | PMC13348370 · CC BY-NC-SA 4.0 (JOCR standard licence; API returned copyright © Indian Orthopaedic Research Group, licence type null) |
| V2-21 | Chondroblastoma (F, 15 th) | 8 | **1** | 17 | Chondroblastoma +17; Chondromyxoid fibroma +12; Clear cell chondrosarcoma +7 | PMC12422696 · CC BY-NC-SA 4.0 (JOCR standard licence; API returned copyright © Indian Orthopaedic Research Group, licence type null) |
| V2-22 | Chondroblastoma (F, 12 th) | 7 | **1** | 13 | Chondroblastoma +13; Chondromyxoid fibroma +11; Aneurysmal bone cyst +10 | PMC11981486 · CC BY-NC-SA 4.0 (JOCR standard licence; API returned copyright © Indian Orthopaedic Research Group, licence type null) |
| V2-23 | Clear cell chondrosarcoma (M, 58 th) | 9 | 2 | 11 | Central chondrosarcoma +11; Clear cell chondrosarcoma +11; Bone metastasis +6 | PMC8719253 · CC BY-NC-ND 4.0 (Spandidos standard licence; API returned copyright © Hoshi et al., licence type null) |
| V2-24 | Clear cell chondrosarcoma (M, 65 th) | 6 | 3 | 6 | Central chondrosarcoma +9; Bone metastasis +7; Clear cell chondrosarcoma +6 | PMC4900123 · CC BY-NC-ND 4.0 |
| V2-25 | Chondromyxoid fibroma (F, 11 th) | 10 | 3 | 14 | Langerhans cell histiocytosis +16; Aneurysmal bone cyst +15; Chondromyxoid fibroma +14 | PMC12665491 · CC BY 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-26 | Chondromyxoid fibroma (M, 17 th) | 6 | **1** | 13 | Chondromyxoid fibroma +13; Simple +13; Aneurysmal bone cyst +12 | PMC10823460 · CC BY 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-27 | Non-ossifying fibroma / fibrous cortical defect (M, 8 th) | 8 | **1** | 14 | Non-ossifying fibroma / fibrous cortical defect +14; Osteoid osteoma +14; Osteofibrous dysplasia – adamantinoma spectrum +12 | PMC13248598 · CC BY-NC-SA 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-28 | Non-ossifying fibroma / fibrous cortical defect (F, 16 th) | 8 | 3 | 15 | Chondromyxoid fibroma +16; Aneurysmal bone cyst +15; Non-ossifying fibroma / fibrous cortical defect +15 | PMC10591400 · CC BY 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-29 | Simple (unicameral) bone cyst (M, 13 th) | 11 | **1** | 19 | Simple +19; Fibrous dysplasia +17; Aneurysmal bone cyst +16 | PMC9831237 · CC BY-NC-SA 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-30 | Simple (unicameral) bone cyst (M, 8 th) | 7 | **1** | 15 | Simple +15; Aneurysmal bone cyst +12; Fibrous dysplasia +12 | PMC11414723 · CC BY 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-31 | Desmoplastic fibroma of bone (M, 16 th) | 8 | 9 | 10 | Simple +15; Aneurysmal bone cyst +14; Chondromyxoid fibroma +13 | PMC12237495 · CC BY-NC-SA 4.0 (journal default; PubMed metadata gives only copyright statement) |
| V2-32 | Desmoplastic fibroma of bone (M, 28 th) | 8 | 6 | 8 | Central chondrosarcoma +12; Giant cell tumour of bone +9; Langerhans cell histiocytosis +9 | PMC12282707 · Creative Commons (Wolters Kluwer open-access; variant CC BY or CC BY-NC-ND not stated in PubMed metadata) |
| V2-33 | Enchondroma (M, 14 th) | 8 | **1** | 13 | Enchondroma +13; Chondromyxoid fibroma +11; Fibrous dysplasia +10 | PMC13518103 · CC BY 4.0 (journal default) |
| V2-34 | Enchondroma (M, 20 th) | 10 | 3 | 11 | Clear cell chondrosarcoma +15; Chondroblastoma +13; Enchondroma +11 | PMC10182580 · CC BY-NC-SA 4.0 (journal default) |
| V2-35 | Central chondrosarcoma (incl. atypical cartilaginous tumour / grade 1) (M, 39 th) | 6 | 13 | 7 | Brown tumour of hyperparathyroidism +12; Desmoplastic fibroma of bone +12; Giant cell tumour of bone +12 | PMC12276759 · CC BY 4.0 (journal default) |
| V2-36 | Central chondrosarcoma (incl. atypical cartilaginous tumour / grade 1) (M, 60 th) | 6 | **1** | 11 | Central chondrosarcoma +11; Bone metastasis +5; Chondromyxoid fibroma +5 | PMC12281037 · CC BY-NC-ND 4.0 (journal default; API reports 'All rights reserved') |
| V2-37 | Osteochondroma (F, 23 th) | 4 | **1** | 8 | Osteochondroma +8; Osteoid osteoma +6; Stress / insufficiency fracture +5 | PMC13696070 · CC BY 4.0 (journal default) |
| V2-38 | Osteochondroma (M, 8 th) | 6 | **1** | 6 | Osteochondroma +6; Langerhans cell histiocytosis +5; Aneurysmal bone cyst +3 | PMC13552172 · CC BY-NC-SA 4.0 (journal default) |
| V2-39 | Intraosseous lipoma (M, 21 th) | 7 | 7 | -1 | Osteofibrous dysplasia – adamantinoma spectrum +11; Non-ossifying fibroma / fibrous cortical defect +10; Fibrous dysplasia +9 | PMC11752428 · CC BY-NC 4.0 (journal default; API reports 'All rights reserved') |
| V2-40 | Intraosseous lipoma (F, 27 th) | 4 | 23 | 4 | Osteofibrous dysplasia – adamantinoma spectrum +8; Ewing sarcoma +8; Langerhans cell histiocytosis +8 | PMC10092402 · CC BY-NC-SA 4.0 (journal default) |
| V2-41 | Osteoid osteoma (F, 12 th) | 7 | **1** | 14 | Osteoid osteoma +14; Fibrous dysplasia +13; Osteofibrous dysplasia – adamantinoma spectrum +11 | PMC8870413 · CC BY 4.0 |
| V2-42 | Osteoid osteoma (M, 15 th) | 7 | 3 | 12 | Fibrous dysplasia +13; Non-ossifying fibroma / fibrous cortical defect +13; Osteoid osteoma +12 | PMC9499060 · CC BY-NC-SA 3.0 (journal default; not returned by API) |
| V2-43 | Osteoblastoma (F, 14 th) | 6 | 2 | 8 | Aneurysmal bone cyst +10; Osteoblastoma +8; Telangiectatic osteosarcoma +8 | PMC6794550 · CC BY 4.0 (journal default; not returned by API) |
| V2-44 | Osteoblastoma (M, 22 th) | 10 | **1** | 9 | Osteoblastoma +9; Osteochondroma +8; Fibrous dysplasia +7 | PMC3857978 · CC BY 3.0 |
| V2-45 | Fibrous dysplasia (M, 25 th) | 8 | **1** | 15 | Fibrous dysplasia +15; Chondromyxoid fibroma +12; Non-ossifying fibroma / fibrous cortical defect +12 | PMC10731395 · CC BY 4.0 (journal default; not returned by API) |
| V2-46 | Fibrous dysplasia (F, 70 th) | 8 | **1** | 7 | Fibrous dysplasia +7; Paget disease of bone +6; Vertebral haemangioma +2 | PMC3529877 · CC BY 3.0 |
| V2-47 | Osteofibrous dysplasia – adamantinoma spectrum (M, 55 th) | 8 | **1** | 10 | Osteofibrous dysplasia – adamantinoma spectrum +10; Brown tumour of hyperparathyroidism +10; Giant cell tumour of bone +10 | PMC10979669 · CC BY-NC 3.0 (journal default; not returned by API) |
| V2-48 | Osteofibrous dysplasia – adamantinoma spectrum (F, 13 th) | 7 | 11 | 8 | Chondromyxoid fibroma +16; Aneurysmal bone cyst +15; Non-ossifying fibroma / fibrous cortical defect +15 | PMC4719351 · CC BY-NC-SA 3.0 |
| V2-49 | Langerhans cell histiocytosis (eosinophilic granuloma) (F, 11 bulan) | 11 | 2 | 16 | Ewing sarcoma +17; Langerhans cell histiocytosis +16; Osteomyelitis +13 | PMC12328947 · CC BY-NC-SA 4.0 (journal standard; API returned no licence) |
| V2-50 | Langerhans cell histiocytosis (eosinophilic granuloma) (M, 21 th) | 6 | 3 | 7 | Giant cell tumour of bone +10; Desmoplastic fibroma of bone +7; Langerhans cell histiocytosis +7 | PMC11152733 · CC BY-NC-ND 4.0 (journal standard; API statement 'All rights reserved') |
| V2-51 | Vertebral haemangioma (M, 18 th) | 6 | 13 | 0 | Giant cell tumour of bone +8; Langerhans cell histiocytosis +8; Telangiectatic osteosarcoma +8 | PMC5088736 · CC BY |
| V2-52 | Vertebral haemangioma (F, 59 th) | 4 | 8 | 3 | Bone metastasis +7; Chordoma +7; Central chondrosarcoma +6 | PMC7008654 · CC BY-NC-SA 4.0 (journal standard; API returned no licence) |
| V2-53 | Chordoma (F, 56 th) | 7 | **1** | 13 | Chordoma +13; Central chondrosarcoma +11; Bone metastasis +10 | PMC10053398 · CC BY-NC-ND 4.0 (journal standard; API returned no licence) |
| V2-54 | Chordoma (M, 39 th) | 7 | **1** | 12 | Chordoma +12; Primary lymphoma of bone +11; Skeletal tuberculosis +11 | PMC10566828 · CC BY-NC-ND 4.0 (journal standard; API returned no licence) |
| V2-55 | Plasma cell myeloma / solitary plasmacytoma of bone (M, 64 th) | 7 | 7 | 9 | Primary lymphoma of bone +14; Central chondrosarcoma +11; Bone metastasis +10 | PMC8422016 · CC BY-NC-SA 4.0 (journal standard; API returned no licence) |
| V2-56 | Plasma cell myeloma / solitary plasmacytoma of bone (M, 50 th) | 5 | 3 | 9 | Chordoma +10; Bone metastasis +9; Plasma cell myeloma / solitary plasmacytoma of bone +9 | PMC10800741 · CC BY-NC-ND 4.0 (journal standard; API statement 'All rights reserved') |
| V2-57 | Bone metastasis (carcinoma) (F, 58 th) | 8 | **1** | 15 | Bone metastasis +15; Giant cell tumour of bone +10; Skeletal tuberculosis +10 | PMC10666193 · CC BY 4.0 (Cureus default; get_copyright_status returned no licence type) |
| V2-58 | Bone metastasis (carcinoma) (F, 39 th) | 6 | 10 | 7 | Ewing sarcoma +10; Primary lymphoma of bone +10; Giant cell tumour of bone +9 | PMC13088670 · CC BY 4.0 (Cureus default; get_copyright_status returned no licence type) |
| V2-59 | Osteomyelitis (incl. Brodie abscess) (M, 25 th) | 10 | 14 | 8 | Giant cell tumour of bone +16; Chondromyxoid fibroma +15; Non-ossifying fibroma / fibrous cortical defect +13 | PMC11258625 · CC BY-NC-ND 4.0 (IJSCR default; get_copyright_status statement: 'All rights reserved') |
| V2-60 | Osteomyelitis (incl. Brodie abscess) (F, 14 th) | 9 | 8 | 9 | Ewing sarcoma +15; Langerhans cell histiocytosis +14; Telangiectatic osteosarcoma +11 | PMC7371598 · CC BY-NC-ND 4.0 (IJSCR default; get_copyright_status statement: 'All rights reserved') |
| V2-61 | Skeletal tuberculosis (F, 39 th) | 9 | 2 | 12 | Giant cell tumour of bone +17; Skeletal tuberculosis +12; Clear cell chondrosarcoma +11 | PMC10507659 · CC BY 4.0 (Cureus default; get_copyright_status returned no licence type) |
| V2-62 | Skeletal tuberculosis (M, 70 th) | 11 | 5 | 11 | Osteomyelitis +14; Central chondrosarcoma +13; Primary lymphoma of bone +13 | PMC13470397 · CC BY-NC-SA 4.0 (JOCR default; get_copyright_status returned no licence type) |
| V2-63 | Brown tumour of hyperparathyroidism (M, 46 th) | 9 | 13 | 6 | Bone metastasis +16; Central chondrosarcoma +16; Primary lymphoma of bone +14 | PMC11090471 · CC BY 4.0 (Cureus default; get_copyright_status returned no licence type) |
| V2-64 | Brown tumour of hyperparathyroidism (M, 53 th) | 4 | 3 | 8 | Bone metastasis +10; Plasma cell myeloma / solitary plasmacytoma of bone +9; Brown tumour of hyperparathyroidism +8 | PMC6016128 · CC BY 4.0 |
| V2-65 | Medullary bone infarct (F, 56 th) | 4 | **1** | 6 | Medullary bone infarct +6; Bone metastasis +6; Central chondrosarcoma +6 | PMC11327685 · CC BY-NC-SA 4.0 (journal default; not returned by API) |
| V2-66 | Medullary bone infarct (M, 38 th) | 6 | 2 | 13 | Fibrous dysplasia +14; Medullary bone infarct +13; Osteomyelitis +11 | PMC13652368 · Open access, Copyright The Author(s), Wolters Kluwer (licence type not returned by API) |
| V2-67 | Paget disease of bone (M, 64 th) | 5 | 5 | 7 | Intraosseous ganglion / subchondral cyst +10; Bone metastasis +7; Clear cell chondrosarcoma +7 | PMC6710840 · CC BY-NC-SA 4.0 |
| V2-68 | Paget disease of bone (F, 75 th) | 7 | 2 | 10 | Bone metastasis +11; Paget disease of bone +10; Plasma cell myeloma / solitary plasmacytoma of bone +8 | PMC8930305 · CC BY-NC-SA 4.0 (journal default; not returned by API) |
| V2-69 | Enostosis (bone island) (F, 63 th) | 9 | 4 | 7 | Bone metastasis +13; Paget disease of bone +9; Vertebral haemangioma +8 | PMC8127800 · CC BY-NC 4.0 |
| V2-70 | Enostosis (bone island) (M, 24 th) | 6 | **1** | 7 | Enostosis +7; Bizarre parosteal osteochondromatous proliferation +6; Enchondroma +6 | PMC4895955 · CC BY 4.0 |
| V2-71 | Stress / insufficiency fracture (F, 55 th) | 6 | 6 | 4 | Bone metastasis +7; Enostosis +7; Paget disease of bone +6 | PMC3785337 · CC BY 3.0 |
| V2-72 | Stress / insufficiency fracture (M, 4 th) | 7 | 2 | 11 | Osteoid osteoma +11; Stress / insufficiency fracture +11; Osteofibrous dysplasia – adamantinoma spectrum +10 | PMC13009780 · CC BY-NC 4.0 (journal default; not returned by API) |
| V2-73 | Intraosseous ganglion / subchondral cyst (geode) (F, 11 th) | 7 | 2 | 11 | Chondroblastoma +14; Intraosseous ganglion / subchondral cyst +11; Osteoid osteoma +10 | PMC2776581 · CC BY 2.0 |
| V2-74 | Intraosseous ganglion / subchondral cyst (geode) (F, 42 th) | 10 | — (disingkirkan: margin_lodwick=IC, soft_tissue_mass=present) | 3 | Primary lymphoma of bone +15; Central chondrosarcoma +14; Giant cell tumour of bone +14 | PMC8756681 · CC BY 4.0 (BMC default; not returned by API) |

## Kasus dengan peringkat > 1

### V2-02 — Conventional (high-grade central) osteosarcoma (peringkat 7)
- Fitur: `{"age_group": "10-19_unknown", "bone_class": "long_bone", "longitudinal": "diaphysis", "density": "lytic", "cortex": "focal_breach", "soft_tissue_mass": "present"}`
- Lima teratas: ewing_sarcoma (+17), langerhans_cell_histiocytosis (+12), osteosarcoma_telangiectatic (+11), primary_bone_lymphoma (+11), osteosarcoma_periosteal (+10)
- Catatan pengode: Atypical: diaphyseal (midshaft) location and purely lytic geographic appearance without described matrix or periosteal reaction. Lodwick grade not coded: 'geographic' stated but margin definition/sclerosis not described. Histology reported as 'osteoblastic sarcoma' = conventional osteoblastic osteosarcoma. Physeal status not stated.

### V2-03 — Telangiectatic osteosarcoma (peringkat 3)
- Fitur: `{"age_group": "10-19_closed", "bone_class": "long_bone", "transverse": "eccentric", "density": "lytic", "margin_lodwick": "IC", "cortex": "expansion_shell", "soft_tissue_mass": "absent", "periosteal": "present_unspecified"}`
- Lima teratas: giant_cell_tumour_of_bone (+15), aneurysmal_bone_cyst (+14), osteosarcoma_telangiectatic (+12), desmoplastic_fibroma (+10), langerhans_cell_histiocytosis (+10)
- Catatan pengode: Age 18 -> 10-19_closed per brief rule. Longitudinal segment not coded: text says only 'proximal tibia'. Matrix not coded: radiograph showed no internal calcifications but CT showed 'internal amorphous calcifications' (type not characterised). MRI: cystic with fluid-fluid levels and thick enhancing periphery.

### V2-04 — Telangiectatic osteosarcoma (peringkat 11)
- Fitur: `{"age_group": "20-39", "bone_class": "flat_bone", "density": "lytic", "cortex": "expansion_shell", "size_cm": ">5"}`
- Lima teratas: aneurysmal_bone_cyst (+8), chondrosarcoma_central (+8), desmoplastic_fibroma (+8), giant_cell_tumour_of_bone (+8), brown_tumour (+7)
- Catatan pengode: Atypical: pelvic (iliac) site, 3-year slow-growing painless mass, age 33. Radiograph mentions 'intralesional calcifications' but matrix type not characterised, so matrix not coded. Large intra-abdominal extension on MRI but not explicitly described as extraosseous soft-tissue mass; soft_tissue_mass not coded. Diagnosis of TOS made on second histological review of resection specimen.

### V2-07 — Primary lymphoma of bone (peringkat 2)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "long_bone", "density": "lytic", "margin_lodwick": "II", "cortex": "destruction", "soft_tissue_mass": "present"}`
- Lima teratas: bone_metastasis (+12), primary_bone_lymphoma (+12), chondrosarcoma_central (+11), osteosarcoma_telangiectatic (+10), ewing_sarcoma (+9)
- Catatan pengode: 'Worm-eaten' taken as moth-eaten -> Lodwick II. Distal radius is an uncommon PBL site (forearm ~5.6%), but age, lytic moth-eaten destruction with cortical breach and soft-tissue mass are classic. Longitudinal segment not coded (only 'distal radius' stated). No periosteal reaction described.

### V2-08 — Primary lymphoma of bone (peringkat 5)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "long_bone", "density": "lytic", "margin_lodwick": "IC", "cortex": "focal_breach", "soft_tissue_mass": "present"}`
- Lima teratas: ewing_sarcoma (+13), osteosarcoma_telangiectatic (+12), chondrosarcoma_central (+11), giant_cell_tumour_of_bone (+11), primary_bone_lymphoma (+11)
- Catatan pengode: Atypical by age (23; PBL peaks in 5th-6th decades); imaging otherwise classic. Longitudinal not coded: CT describes an epiphyseal-metaphyseal-diaphyseal lesion (figure legend: distal metaphysis) spanning segments beyond a single vocabulary value. Lodwick IC from 'poorly defined borders' in CT figure legend. A cortical fracture is mentioned in the figure legend.

### V2-15 — Bizarre parosteal osteochondromatous proliferation (Nora lesion) (peringkat disingkirkan)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "small_tubular_hand_foot", "longitudinal": "not_applicable", "transverse": "juxtacortical_continuous", "density": "sclerotic", "margin_lodwick": "not_applicable", "cortex": "focal_breach", "matrix": "osteoid", "size_cm": "2-5"}`
- Hard constraint yang menyingkirkan: transverse=juxtacortical_continuous
- Lima teratas: osteochondroma (+7), osteoblastoma (+6), osteoid_osteoma (+6), stress_fracture (+5), osteosarcoma_conventional (+2)
- Catatan pengode: Atypical: MRI (body text and figure legend) states corticomedullary continuity with the phalanx, so coded juxtacortical_continuous; the abstract contradicts this ('no medullary and cortical continuity'). Body text followed. Radiograph described a 'cortical breach' of the proximal phalanx. Cartilage cap on MRI/gross. Histology shows blue bone and binucleated chondrocytes; authors note chondrocytes less bizarre than usual.

### V2-20 — Aneurysmal bone cyst (peringkat 3)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "calcaneus", "longitudinal": "not_applicable", "density": "lytic", "margin_lodwick": "IB", "cortex": "expansion_shell"}`
- Lima teratas: giant_cell_tumour_of_bone (+11), simple_bone_cyst (+10), aneurysmal_bone_cyst (+9), desmoplastic_fibroma (+8), brown_tumour (+7)
- Catatan pengode: Primary ABC in a rare site (calcaneus, 1-2% of ABCs), hence atypical. MRI showed multiloculated lesion with multiple fluid-fluid levels (not in feature vocabulary). Periosteal reaction, soft-tissue component and matrix not described; left blank. Margin from figure legend ('well-defined margins', no sclerosis mentioned).

### V2-23 — Clear cell chondrosarcoma (peringkat 2)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "density": "mixed", "margin_lodwick": "IC", "cortex": "intact", "matrix": "chondroid", "size_cm": "2-5"}`
- Lima teratas: chondrosarcoma_central (+11), clear_cell_chondrosarcoma (+11), bone_metastasis (+6), enchondroma (+6), bpop_nora_lesion (+5)
- Catatan pengode: Classic CCCS presentation (femoral head epiphysis, middle-aged man, chondroid mineralisation). Density coded mixed as an inference from mineralised foci within a heterogeneous (non-sclerotic) lesion; the text does not state 'lytic' or 'mixed' explicitly. Cortex statement is from CT. No preoperative biopsy: diagnosis confirmed on en bloc resection specimen (hemiarthroplasty). Soft tissue and periosteal reaction not described.

### V2-24 — Clear cell chondrosarcoma (peringkat 3)
- Fitur: `{"age_group": "60+", "multiplicity": "multiple", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "soft_tissue_mass": "present", "matrix": "chondroid"}`
- Lima teratas: chondrosarcoma_central (+9), bone_metastasis (+7), clear_cell_chondrosarcoma (+6), osteosarcoma_conventional (+3), periosteal_chondroma (-1)
- Catatan pengode: Atypical, aggressive CCCS: older patient, extraosseous extension with glenohumeral joint invasion, and synchronous skeletal metastases (T1 transverse process, left femur; femoral lesion biopsy-proven) found on bone scan at staging, hence multiplicity coded multiple. Radiographs described only 'dense calcifications' with 'recontouring' of the metaphysis, so density, margin, cortex and periosteal reaction left blank; chondroid matrix and extraosseous extension are CT/MRI findings. Diagnosis by CT-guided needle biopsy (initially read as grade 2 chondrosarcoma) and confirmed on resection. PubMed publication date 2015-12-07; copyright year 2013 (Radiol Case Rep vol 8). Chosen because no other PMC full-text CCCS case report with plain-radiograph description outside the proximal femur could be found (PMC7597505, PMC4293996, PMC5359521 have no PMC full text; PMC7026311 and PMC13676313 lack radiograph description).

### V2-25 — Chondromyxoid fibroma (peringkat 3)
- Fitur: `{"age_group": "10-19_open", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "density": "lytic", "margin_lodwick": "IB", "cortex": "expansion_shell", "periosteal": "lamellated", "matrix": "none", "size_cm": "2-5"}`
- Lima teratas: langerhans_cell_histiocytosis (+16), aneurysmal_bone_cyst (+15), chondromyxoid_fibroma (+14), desmoplastic_fibroma (+14), osteosarcoma_telangiectatic (+13)
- Catatan pengode: Unusual site (proximal fibula) and lamellated periosteal reaction, hence atypical. Physis status inferred from age 11 and sparing of epiphysis. Transverse position not stated. Copyright statement: 'Copyright 2025 Thanate Poosiripinyo et al. Case Reports in Orthopedics published by John Wiley & Sons Ltd.'

### V2-28 — Non-ossifying fibroma / fibrous cortical defect (peringkat 3)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "transverse": "eccentric", "density": "lytic", "margin_lodwick": "IA", "cortex": "focal_breach"}`
- Lima teratas: chondromyxoid_fibroma (+16), aneurysmal_bone_cyst (+15), non_ossifying_fibroma (+15), osteomyelitis (+13), chondroblastoma (+12)
- Catatan pengode: Distal femoral metaphysis, eccentric, sclerotic rim and internal septation ('separation could be seen inside') are classic; medial cortical discontinuity reflects chronic micro-fracture with secondary genu valgum. Preoperative puncture biopsy was equivocal (NOF vs GCT); final diagnosis NOF on resection histology plus MDT. Copyright statement: '2023. BioMed Central Ltd., part of Springer Nature.'

### V2-31 — Desmoplastic fibroma of bone (peringkat 9)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "density": "lytic", "margin_lodwick": "IB", "cortex": "expansion_shell", "periosteal": "none", "size_cm": "2-5"}`
- Lima teratas: simple_bone_cyst (+15), aneurysmal_bone_cyst (+14), chondromyxoid_fibroma (+13), giant_cell_tumour_of_bone (+13), fibrous_dysplasia (+12)
- Catatan pengode: Proximal femur (base of femoral neck to intertrochanteric region); longitudinal segment not named explicitly so left uncoded. Transverse position not stated. Initially mistaken for a bone cyst. Copyright statement: 'Copyright: Indian Orthopaedic Research Group.'

### V2-32 — Desmoplastic fibroma of bone (peringkat 6)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "flat_bone", "density": "lytic", "margin_lodwick": "IB", "cortex": "destruction", "soft_tissue_mass": "present", "size_cm": ">5"}`
- Lima teratas: chondrosarcoma_central (+12), giant_cell_tumour_of_bone (+9), langerhans_cell_histiocytosis (+9), plasmacytoma_myeloma (+9), skeletal_tuberculosis (+9)
- Catatan pengode: Aggressive-appearing iliac DFB with cortical destruction, massive soft tissue mass and interval progression over 4 months; peripheral high-density areas were reactive bone at the iliac edge, not matrix (lesion itself lytic). Margin coded IB from combined CT (no sclerotic rim) and MRI (well-defined); radiograph alone does not characterise the margin. Pseudo-trabeculation on follow-up CT. Periosteal reaction not described. Copyright statement: 'Copyright 2025 the Author(s). Published by Wolters Kluwer Health, Inc.'

### V2-34 — Enchondroma (peringkat 3)
- Fitur: `{"age_group": "20-39", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "density": "lytic", "margin_lodwick": "IB", "cortex": "intact", "soft_tissue_mass": "absent", "periosteal": "none", "matrix": "chondroid", "size_cm": "2-5"}`
- Lima teratas: clear_cell_chondrosarcoma (+15), chondroblastoma (+13), enchondroma (+11), chondromyxoid_fibroma (+9), periosteal_chondroma (+9)
- Catatan pengode: Atypical site (femoral head/epiphysis). Matrix coded chondroid from 'calcified matrix' in a histologically cartilaginous lesion; the pattern (rings/arcs) is not described - reviewer may prefer to drop. CT additionally reports 'mild expansion' and 'no obvious adjacent cortical breach'; cortex coded intact from the radiograph statement. No night pain reported. Licence not returned by API; JOCR publishes under CC BY-NC-SA 4.0.

### V2-35 — Central chondrosarcoma (incl. atypical cartilaginous tumour / grade 1) (peringkat 13)
- Fitur: `{"age_group": "20-39", "bone_class": "flat_bone", "density": "lytic", "margin_lodwick": "IB", "periosteal": "none", "matrix": "none"}`
- Lima teratas: brown_tumour (+12), desmoplastic_fibroma (+12), giant_cell_tumour_of_bone (+12), plasmacytoma_myeloma (+12), aneurysmal_bone_cyst (+11)
- Catatan pengode: Pelvic (periacetabular) conventional central chondrosarcoma; grade 1 on biopsy, grade 2 on resection. Atypical in lacking matrix mineralization. Margin coded IB from 'well-demarcated' on MRI/CT; radiograph legend calls it 'aggressive-looking lytic lesion' - conflicting, reviewer may drop. 'Nocturnal discomfort' reported but no NSAID response stated, so no clinical flag. Licence not returned by API; Cureus publishes under CC BY 4.0.

### V2-39 — Intraosseous lipoma (peringkat 7)
- Fitur: `{"age_group": "20-39", "bone_class": "long_bone", "transverse": "cortical", "density": "sclerotic", "margin_lodwick": "IA", "matrix": "ground_glass", "size_cm": "2-5"}`
- Lima teratas: adamantinoma_ofd_spectrum (+11), non_ossifying_fibroma (+10), fibrous_dysplasia (+9), osteoblastoma (+6), enchondroma (+0)
- Catatan pengode: Atypical intracortical/subcortical distal tibial lipoma appearing dense on radiograph (initially read as fibrous lesion); MRI signal was low on T1, i.e. not fat-like - likely involuted (Milgram stage III). Matrix 'ground_glass' coded literally from CT wording; reviewer may drop. Histopathology quoted from Figure 2 legend. Licence: API gives 'All rights reserved'; WJCC publishes under CC BY-NC 4.0 - verify on PMC before reuse.

### V2-40 — Intraosseous lipoma (peringkat 23)
- Fitur: `{"age_group": "20-39", "bone_class": "long_bone", "longitudinal": "diaphysis", "density": "lytic"}`
- Lima teratas: adamantinoma_ofd_spectrum (+8), ewing_sarcoma (+8), langerhans_cell_histiocytosis (+8), osteoid_osteoma (+8), chondromyxoid_fibroma (+7)
- Catatan pengode: Case #1 of a four-case series (only this case has a plain-radiograph description and histology). Humeral diaphyseal lipoma with cystic change on MRI; sparse radiographic description, margin/cortex/periosteal not stated. Licence not returned by API; JOCR publishes under CC BY-NC-SA 4.0.

### V2-42 — Osteoid osteoma (peringkat 3)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "density": "mixed", "margin_lodwick": "IA", "clinical_flags": ["night_pain_nsaid_relief"]}`
- Lima teratas: fibrous_dysplasia (+13), non_ossifying_fibroma (+13), osteoid_osteoma (+12), osteomyelitis (+12), bone_infarct (+10)
- Catatan pengode: Case 1 of 2 in the report (Case 2 is a 13-year-old boy, same site). Intra-articular femoral neck lesion; radiograph at 6 months was normal, repeat radiograph at 1 year showed classic findings. 'Femoral neck' mapped to longitudinal=metaphysis (anatomical convention; not stated verbatim). Transverse position not stated - left blank. Nidus size for Case 1 not stated. Licence: JOCR articles carry CC BY-NC-SA 3.0 on PMC; API returned null.

### V2-43 — Osteoblastoma (peringkat 2)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "spine_posterior", "density": "lytic", "cortex": "expansion_shell", "soft_tissue_mass": "present"}`
- Lima teratas: aneurysmal_bone_cyst (+10), osteoblastoma (+8), osteosarcoma_telangiectatic (+8), langerhans_cell_histiocytosis (+7), giant_cell_tumour_of_bone (+6)
- Catatan pengode: Osteoblastoma of L3 pedicle/posterior elements with co-existent secondary ABC; soft-tissue component with fluid-fluid levels is largely the ABC part. Plain film: lytic L3 lesion with absent left pedicle ('winking owl sign'); expansion and soft-tissue extension described on MRI. MRI also noted an 'ivory vertebral body at L3' (not coded). Histology debated (atypia) but final diagnosis benign osteoblastoma with secondary ABC. Margin, periosteal reaction, matrix and size not stated.

### V2-48 — Osteofibrous dysplasia – adamantinoma spectrum (peringkat 11)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "transverse": "eccentric", "density": "lytic", "cortex": "expansion_shell"}`
- Lima teratas: chondromyxoid_fibroma (+16), aneurysmal_bone_cyst (+15), non_ossifying_fibroma (+15), giant_cell_tumour_of_bone (+12), osteosarcoma_telangiectatic (+11)
- Catatan pengode: Osteofibrous dysplasia (benign end of spectrum), anterior tibia, middle third; discussion adds 'involvement of anterior cortex of the tibia with mild bowing ... multiple lucencies with intervening sclerotic areas'. Margin, periosteal reaction and soft-tissue status not stated. Biopsy-confirmed before extraperiosteal excision. Physeal status not stated.

### V2-49 — Langerhans cell histiocytosis (eosinophilic granuloma) (peringkat 2)
- Fitur: `{"age_group": "0-9", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "transverse": "central", "density": "lytic", "margin_lodwick": "IB", "cortex": "focal_breach", "soft_tissue_mass": "present", "periosteal": "present_unspecified", "size_cm": "2-5"}`
- Lima teratas: ewing_sarcoma (+17), langerhans_cell_histiocytosis (+16), osteomyelitis (+13), osteosarcoma_telangiectatic (+12), desmoplastic_fibroma (+11)
- Catatan pengode: IHC S100+, CD1a+, Langerin+, CD68+. transverse, cortex, soft_tissue_mass dan periosteal dikodekan dari MRI (pelengkap). Radiograf menyebut 'expansile' (bisa juga expansion_shell) tetapi MRI menyebut destruksi korteks fokal dengan komponen jaringan lunak sehingga dipilih focal_breach. PET-CT menyebut 'ill-defined permeative' yang bertentangan dengan deskripsi radiograf 'narrow zone of transition and clear boundaries'; margin dikodekan dari radiograf. size_cm tepat 5 cm (batas kelas). Atypical: usia 11 bulan dan lokasi radius jarang untuk LCH; progresi cepat dalam 4 minggu.

### V2-50 — Langerhans cell histiocytosis (eosinophilic granuloma) (peringkat 3)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "clavicle", "density": "lytic", "margin_lodwick": "IB", "cortex": "endosteal_scalloping"}`
- Lima teratas: giant_cell_tumour_of_bone (+10), desmoplastic_fibroma (+7), langerhans_cell_histiocytosis (+7), aneurysmal_bone_cyst (+6), brown_tumour (+6)
- Catatan pengode: Histologi: sel tumor eosinofilik dengan nukleus beralur, eosinofil, sel datia; CD1a+, CD45-, CD30-, CD138-. cortex 'cortical thinning' dikodekan sebagai endosteal_scalloping (penipisan korteks dari sisi endosteal; tidak ada kata scalloping eksplisit). Tidak ada deskripsi periosteal/jaringan lunak pada teks. Gambaran litik well-marginated klasik untuk LCH; usia 21 th di atas puncak usia LCH (catatan demografis). Pasien dari Indonesia (Universitas Gadjah Mada).

### V2-51 — Vertebral haemangioma (peringkat 13)
- Fitur: `{"age_group": "10-19_closed", "multiplicity": "solitary", "bone_class": "spine_body", "density": "lytic", "cortex": "expansion_shell", "soft_tissue_mass": "present"}`
- Lima teratas: giant_cell_tumour_of_bone (+8), langerhans_cell_histiocytosis (+8), osteosarcoma_telangiectatic (+8), skeletal_tuberculosis (+7), aneurysmal_bone_cyst (+6)
- Catatan pengode: Hemangioma vertebra agresif T8 dengan gambaran klasik: trabekulasi vertikal/jail-bar pada radiograf, corduroy/polka-dot pada CT. Lesi melibatkan korpus dan meluas ke elemen posterior (pedikel, lamina). multiplicity dikodekan solitary karena hanya satu level (T8) yang dideskripsikan. cortex (ekspansi) dari CT dan soft_tissue_mass (komponen epidural) dari MRI sebagai pelengkap. Usia 18 th lebih muda dari biasanya.

### V2-52 — Vertebral haemangioma (peringkat 8)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "spine_body", "soft_tissue_mass": "present"}`
- Lima teratas: bone_metastasis (+7), chordoma (+7), chondrosarcoma_central (+6), plasmacytoma_myeloma (+6), primary_bone_lymphoma (+6)
- Catatan pengode: Hemangioma vertebra agresif L3. Radiograf AP/lateral + CT menunjukkan striasi dan arsitektur 'honeycomb' (tanda khas VH) tetapi densitas (litik/sklerotik), margin, dan korteks tidak dideskripsikan sehingga tidak dikodekan. Biopsi CT-guided transpedikular 'highly suggestive of a hemangioma', dikonfirmasi biopsi terbuka intraoperatif. Deskripsi radiograf relatif tipis.

### V2-55 — Plasma cell myeloma / solitary plasmacytoma of bone (peringkat 7)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "density": "lytic", "cortex": "focal_breach", "soft_tissue_mass": "present"}`
- Lima teratas: primary_bone_lymphoma (+14), chondrosarcoma_central (+11), bone_metastasis (+10), osteomyelitis (+10), osteosarcoma_conventional (+10)
- Catatan pengode: Plasmasitoma soliter tulang femur proksimal dengan fraktur patologis subtrokanter. Serum elektroforesis normal, urin negatif protein myeloma, PET tanpa lesi lain. longitudinal 'metaphysis' dikodekan dari regio intertrokanter/trokanter minor (lokasi anatomis metafisis femur proksimal; MRI). soft_tissue_mass dari MRI (pelengkap). Margin radiograf tidak dideskripsikan (MRI menyebut well-defined, tidak dipakai untuk Lodwick).

### V2-56 — Plasma cell myeloma / solitary plasmacytoma of bone (peringkat 3)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "spine_body", "density": "lytic", "soft_tissue_mass": "present"}`
- Lima teratas: chordoma (+10), bone_metastasis (+9), plasmacytoma_myeloma (+9), primary_bone_lymphoma (+8), chondrosarcoma_central (+7)
- Catatan pengode: Plasmasitoma soliter tulang C2 (korpus + odontoid, meluas ke arkus posterior kanan dan jaringan lunak pada MRI). Jenis kelamin disimpulkan dari 'he complained' dalam teks. Biopsi CT-guided inkonklusif; diagnosis dari kuretase-biopsi bedah arkus posterior C2. multiplicity solitary mengikuti diagnosis SBP (myeloma disingkirkan). Deskripsi radiograf tipis ('lytic image'); margin/korteks tidak dikodekan. Lokasi servikal atas jarang untuk SBP, namun lesi litik vertebra pada dekade ke-5 adalah presentasi khas.

### V2-58 — Bone metastasis (carcinoma) (peringkat 10)
- Fitur: `{"age_group": "20-39", "multiplicity": "multiple", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "density": "lytic", "soft_tissue_mass": "present"}`
- Lima teratas: ewing_sarcoma (+10), primary_bone_lymphoma (+10), giant_cell_tumour_of_bone (+9), osteosarcoma_telangiectatic (+9), chondrosarcoma_central (+8)
- Catatan pengode: Primary unknown at presentation (partial thyroidectomy 20 years earlier for hyperthyroidism; no known malignancy) so known_primary_malignancy not flagged. 'Subtrochanteric' coded as metadiaphysis (coder interpretation). Pathological fracture present; margin, cortex and periosteal reaction not described. Multiplicity from CT.

### V2-59 — Osteomyelitis (incl. Brodie abscess) (peringkat 14)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "transverse": "eccentric", "density": "lytic", "margin_lodwick": "IB", "cortex": "endosteal_scalloping", "soft_tissue_mass": "absent", "size_cm": "2-5"}`
- Lima teratas: giant_cell_tumour_of_bone (+16), chondromyxoid_fibroma (+15), non_ossifying_fibroma (+13), aneurysmal_bone_cyst (+12), desmoplastic_fibroma (+12)
- Catatan pengode: Microbiologically confirmed (culture positive; organism name rendered in italics and dropped by the full-text extractor, probably Staphylococcus). TB culture negative. No sclerotic rim mentioned on radiograph, so IB not IA. 'Erosion and thinning of lateral cortex' (MRI) coded as endosteal_scalloping. Size 50 mm is exactly at the 5 cm boundary, coded 2-5. Labs normal, no fever, so no infection flag. Incidental finding after ankle sprain.

### V2-60 — Osteomyelitis (incl. Brodie abscess) (peringkat 8)
- Fitur: `{"age_group": "10-19_unknown", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "diaphysis", "density": "lytic", "margin_lodwick": "IB", "cortex": "focal_breach", "soft_tissue_mass": "present", "size_cm": ">5"}`
- Lima teratas: ewing_sarcoma (+15), langerhans_cell_histiocytosis (+14), osteosarcoma_telangiectatic (+11), osteosarcoma_periosteal (+10), chondrosarcoma_central (+9)
- Catatan pengode: Culture-confirmed subacute osteomyelitis (organism name dropped by extractor, likely Staphylococcus aureus). Physeal status not stated. Radiograph describes 'cortical bone hypertrophy' (cortical thickening) but no periosteal reaction pattern is named, so periosteal left uncoded. Soft-tissue 'mass' here is an extraosseous abscess on MRI. Cortical defect from CT. Inflammatory markers normal, afebrile.

### V2-61 — Skeletal tuberculosis (peringkat 2)
- Fitur: `{"age_group": "20-39", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "transverse": "eccentric", "density": "lytic", "cortex": "focal_breach", "soft_tissue_mass": "present", "periosteal": "none"}`
- Lima teratas: giant_cell_tumour_of_bone (+17), skeletal_tuberculosis (+12), clear_cell_chondrosarcoma (+11), primary_bone_lymphoma (+11), osteomyelitis (+9)
- Catatan pengode: Histologically confirmed; no culture reported. Lesion described as 'geographic' without statement of sclerotic rim or well/ill-defined margin, so margin_lodwick left uncoded. Epiphyseal (tibial plateau) with extension toward diaphysis; coded epiphysis_apophysis. Eccentric position from MRI ('external part'). Cortical rupture and soft-tissue extension from MRI. Afebrile, normal ESR, mildly raised CRP: no infection flag.

### V2-62 — Skeletal tuberculosis (peringkat 5)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "metaphysis", "density": "lytic", "margin_lodwick": "IB", "cortex": "focal_breach", "soft_tissue_mass": "present", "periosteal": "present_unspecified", "size_cm": "2-5", "clinical_flags": ["fever_or_infection_signs"]}`
- Lima teratas: osteomyelitis (+14), chondrosarcoma_central (+13), primary_bone_lymphoma (+13), bone_metastasis (+11), skeletal_tuberculosis (+11)
- Catatan pengode: Confirmed by CBNAAT (M. tuberculosis) and histopathology; bacterial/fungal cultures negative. Immunocompetent, afebrile but with warm tender swelling and markedly raised inflammatory markers (coded as infection signs). Radiograph text body says 'faint lucent area' and 'mild periosteal reaction'; figure legend says 'well-defined lytic lesion ... cortical thinning and early breach'. Soft-tissue component is a periosseous abscess (MRI/CT). Size from MRI cavity (2.1 cm, just above 2). Mimicked Brodie abscess.

### V2-63 — Brown tumour of hyperparathyroidism (peringkat 13)
- Fitur: `{"age_group": "40-59", "multiplicity": "multiple", "bone_class": "long_bone", "longitudinal": "metadiaphysis", "transverse": "central", "density": "lytic", "cortex": "destruction", "soft_tissue_mass": "present", "size_cm": ">5"}`
- Lima teratas: bone_metastasis (+16), chondrosarcoma_central (+16), primary_bone_lymphoma (+14), plasmacytoma_myeloma (+13), skeletal_tuberculosis (+11)
- Catatan pengode: Secondary hyperparathyroidism (ESRD on haemodialysis 17 yr, PTH 2182). Biopsy-proven OFC/brown tumour. Displaced pathological fracture after trauma. Density coded lytic from 'destructive process' + MRI 'complete destruction' (not literally 'lytic' for the humeral lesion). Multiplicity coded from additional ulnar lytic/cortical foci described on hand and elbow radiographs (reader interpretation). Cortical destruction and soft-tissue component from MRI. Margin and periosteal reaction not described.

### V2-64 — Brown tumour of hyperparathyroidism (peringkat 3)
- Fitur: `{"age_group": "40-59", "multiplicity": "multiple", "bone_class": "long_bone", "density": "lytic"}`
- Lima teratas: bone_metastasis (+10), plasmacytoma_myeloma (+9), brown_tumour (+8), bone_infarct (+7), giant_cell_tumour_of_bone (+7)
- Catatan pengode: Index lesion: distal ulna (biopsied and resected). Initially misdiagnosed as GCT on biopsy; brown tumour established by multifocality, hypercalcaemia (14.5 mg/dl), PTH 1453 pg/mL and resected parathyroid carcinoma; lesions regressed after parathyroidectomy. Radiograph description minimal: longitudinal position, margin, cortex, periosteal and soft tissue not stated for the ulna (cortical disruption/periosteal new bone described only on histology, not coded). Classic multifocal presentation.

### V2-66 — Medullary bone infarct (peringkat 2)
- Fitur: `{"age_group": "20-39", "multiplicity": "multiple", "bone_class": "long_bone", "transverse": "central", "density": "mixed", "margin_lodwick": "IA"}`
- Lima teratas: fibrous_dysplasia (+14), bone_infarct (+13), osteomyelitis (+11), enchondroma (+9), intraosseous_lipoma (+8)
- Catatan pengode: Accepted under the brief's fallback: no histology of the infarct (histopathology confirmed only synovial osteochondromatosis), but unequivocal classic radiograph/CT/MRI serpiginous pattern plus bone scan. Lesions in distal femur and proximal tibia (plus asymptomatic shoulder lesion on scintigraphy). Risk factors: diving, heavy smoking. Longitudinal segment not stated explicitly, left uncoded.

### V2-67 — Paget disease of bone (peringkat 5)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "density": "lytic"}`
- Lima teratas: intraosseous_ganglion_geode (+10), bone_metastasis (+7), clear_cell_chondrosarcoma (+7), giant_cell_tumour_of_bone (+7), paget_disease (+7)
- Catatan pengode: Monostotic, predominantly lytic-phase Paget's of proximal femur, biopsy-proven. Lesion spans head/neck/trochanters into the body of the femur (coded at epiphysis_apophysis as the described epicentre). CT additionally showed remaining trabeculae 'thickened and sclerotized' (mixed on CT), but radiograph described only lysis. ALP 1.5x ULN. No prior Paget-directed therapy before biopsy.

### V2-68 — Paget disease of bone (peringkat 2)
- Fitur: `{"age_group": "60+", "multiplicity": "multiple", "bone_class": "spine_body", "longitudinal": "not_applicable", "density": "sclerotic", "margin_lodwick": "not_applicable", "cortex": "expansion_shell"}`
- Lima teratas: bone_metastasis (+11), paget_disease (+10), plasmacytoma_myeloma (+8), vertebral_haemangioma (+7), brown_tumour (+4)
- Catatan pengode: Index lesion L2 (transpedicular biopsy). Polyostotic: right hemipelvis and left proximal femur show mixed lucency/sclerosis with cortical thickening. ALP ten-fold elevated. MRI: enlarged L2 body and posterior elements with preserved intraosseous fat.

### V2-69 — Enostosis (bone island) (peringkat 4)
- Fitur: `{"age_group": "60+", "multiplicity": "solitary", "bone_class": "spine_body", "longitudinal": "not_applicable", "transverse": "central", "density": "sclerotic", "margin_lodwick": "not_applicable", "size_cm": "2-5", "clinical_flags": ["known_primary_malignancy"]}`
- Lima teratas: bone_metastasis (+13), paget_disease (+9), vertebral_haemangioma (+8), enostosis (+7), primary_bone_lymphoma (+7)
- Catatan pengode: Giant bone island (3.15 cm) of T7 coexisting with vertebral haemangioma, biopsy-proven during vertebroplasty for separate osteolytic metastases in other vertebrae (multiplicity coded for the bone island itself). No dedicated plain radiograph described; findings from CT ('radiographic images'), MRI (low T1/T2 signal) and PET-CT (low FDG uptake). Mimic of osteoblastic metastasis.

### V2-71 — Stress / insufficiency fracture (peringkat 6)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "flat_bone", "longitudinal": "not_applicable", "density": "sclerotic", "margin_lodwick": "not_applicable"}`
- Lima teratas: bone_metastasis (+7), enostosis (+7), paget_disease (+6), chondrosarcoma_central (+4), primary_bone_lymphoma (+4)
- Catatan pengode: Para-acetabular insufficiency fracture referred as pelvic bone tumour. Open biopsy non-neoplastic; pain resolved at 6 months and MRI near-normal at 8 months, confirming insufficiency fracture. Radiograph/CT showed no fracture line; MRI diffuse marrow oedema of hemipelvis. Post-hysterectomy-ovariectomy on hormone replacement, normal BMD.

### V2-72 — Stress / insufficiency fracture (peringkat 2)
- Fitur: `{"age_group": "0-9", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "diaphysis", "transverse": "cortical", "soft_tissue_mass": "absent", "periosteal": "present_unspecified"}`
- Lima teratas: osteoid_osteoma (+11), stress_fracture (+11), adamantinoma_ofd_spectrum (+10), langerhans_cell_histiocytosis (+9), osteomyelitis (+8)
- Catatan pengode: Paediatric mid-fibular stress fracture initially suspected as malignancy on radiograph. Biopsy deliberately deferred; diagnosis confirmed by CT fracture line and callus at 1 month and radiographic healing at 2 months. Periosteal reaction described as 'irregular' on CT and 'circumferential thickening' in abstract without a vocabulary-matching pattern, hence present_unspecified. 'Suspicious linear cortical defect' on MRI represents the fracture line, so cortex left uncoded. Inflammatory markers normal, no fever.

### V2-73 — Intraosseous ganglion / subchondral cyst (geode) (peringkat 2)
- Fitur: `{"age_group": "10-19_open", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "density": "lytic", "margin_lodwick": "IA", "size_cm": "<2"}`
- Lima teratas: chondroblastoma (+14), intraosseous_ganglion_geode (+11), osteoid_osteoma (+10), osteomyelitis (+10), chondromyxoid_fibroma (+9)
- Catatan pengode: Subchondral intraosseous ganglion of lateral femoral condyle, histologically confirmed after arthroscopic curettage; MRI fluid signal (low T1, high T2). Age 11 implies open physes (age_group 10-19_open per brief rule), though physeal status not stated. Imaging appearance classic; paediatric age is unusual for this entity. Cortex/periosteal/soft tissue not described.

### V2-74 — Intraosseous ganglion / subchondral cyst (geode) (peringkat disingkirkan)
- Fitur: `{"age_group": "40-59", "multiplicity": "solitary", "bone_class": "long_bone", "longitudinal": "epiphysis_apophysis", "density": "lytic", "margin_lodwick": "IC", "cortex": "focal_breach", "soft_tissue_mass": "present", "matrix": "none", "size_cm": "2-5"}`
- Hard constraint yang menyingkirkan: margin_lodwick=IC, soft_tissue_mass=present
- Lima teratas: primary_bone_lymphoma (+15), chondrosarcoma_central (+14), giant_cell_tumour_of_bone (+14), bone_metastasis (+13), skeletal_tuberculosis (+13)
- Catatan pengode: Olecranon (ulnar apophysis/juxta-articular) intraosseous ganglion mimicking chondrosarcoma on MRI (lobulated, peripheral enhancement, prominent endosteal scalloping, cortical breach, extraosseous extension). CT showed intralesional gas and no mineralization. MRI size 1.5 x 1.3 x 2.3 cm. Cortex coded at the most severe described finding (focal_breach); endosteal scalloping also described. Histologically confirmed after curettage.

