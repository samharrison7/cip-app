"""
A mapping of chemical names in the CIP dataset to combine duplicate names and
standardise names for easier analysis.
"""

_mapping_canonical_aliases = {
    "1,4-dioxane": ["1,4-Dioxane", "1,4 Dioxane"],
    "PCB-138 (2,2′,3,4,4′,5′-hexachlorobiphenyl)": ["2,2',3,4,4',5'-Hexachlorobiphenyl", "PCBs congener 138"],
    "PCB-153 (2,2',4,4',5,5'-hexachlorobiphenyl)": ["2,2',4,4',5,5'-hexachlorobiphenyl", "PCBs congener 153"],
    "PCB-141 (2,2',3,4,5,5'-hexachlorobiphenyl)": ["2,2',3,4,5,5'-Hexachlorobiphenyl"],
    "PCB-151 (2,2',3,5,5',6-hexachlorobiphenyl)": ["2,2',3,5,5',6-hexachlorobiphenyl"],
    "PCB-52 (2,2',5,5'-tetrachlorobiphenyl)": ["2,2',5,5'-tetrachlorobiphenyl", "PCBs congener 52"],
    "PCB-101 (2,2',4,5,5'-pentachlorobiphenyl)": ["PCBs congener 101"],
    "PCB-118 (2,3',4,4',5-pentachlorobiphenyl)": ["PCBs congener 118"],
    "PCB-180 (2,2',3,4,4',5,5'-heptachlorobiphenyl)": ["PCBs congener 180"],
    "PCB-28 (2,4,4'-trichlorobiphenyl)": ["PCBs congener 28"],
    "2-methoxynaphthalene": ["2-Methoxynaphthalene"],
    "Benzo[a]pyrene": ["benzoapyrene"],
    "Benzo[b]fluoranthene": ["benzo b fluoranthene"],
    "Benzo[k]fluoranthene": ["benzo k fluoranthene"],
    "benzo[ghi]perylene": ["benzo g h i perylene"],
    "Indeno[1,2,3-cd]pyrene": ["indeno 1 2 3 cd pyrene"],
    "Lidocaine": ["Lidocaine (Diocaine)"],
    "Mecoprop": ["MCPP / Mecoprop"],
    "mercury total": ["Mercury (total)"],
    "ortho-hydroxyatorvastatin": ["ortho hydroxyatorvastatin", "ortho-hydroxy atorvastatin (metabolite)"],
    "Pendimethalin": ["Pendimethalin (Penoxalin)"],
    "Perfluorobutane sulfonate": ["Perfluorobutane sulphonate"],
    "Perfluorodecanoic acid (PFDA)": ["Perfluoro Decanoic Acid"],
    "Perfluorododecanoic acid (PFDoDA)": ["Perfluoro Dodecanoic Acid"],
    "Perfluoroheptanoic acid (PFHpA)": ["Perfluoro Heptanoic Acid"],
    "Perfluorohexanoic acid (PFHXA)": ["Perfluoro Hexanoic Acid"],
    "Perfluorononanoic acid (PFNA)": ["Perfluoro Nonanoic Acid"],
    "Perfluorooctane sulfonate (PFOS)": ["Perfluorooctane sulphonate (PFOS)", "PFOS"],
    "Perfluorooctanoic acid (PFOA)": ["PFOA"],
    "Perfluoropentanoic acid (PFPeA)": ["Perfluoro Pentanoic Acid"],
    "Perfluoroundecanoic acid (PFUnDA)": ["Perfluoro Undecanoic Acid"],
    "Prometon (Terbumeton)": ["Prometon or Terbumeton", "Terbumeton or Prometon"],
    "Tributyltin": ["Tributyl tin"],
    "Triclocarban": ["Triclocarban (1-(4-chlorophenyl)-3-(3,4-dichlorophenyl)-urea)"],
    "Triphenyl phosphate (TPPA)": ["Triphenyl phosphate"],
    "Tris(1,3-dichloroisopropyl)phosphate (TDCPP)": ["Tris (1,3-dichloroisopropyl) phosphate", "Tris-(1,3-dichloropropyl) phosphate"]
}

mapping = {alias: canonical for canonical, aliases
           in _mapping_canonical_aliases.items() for alias in aliases}
