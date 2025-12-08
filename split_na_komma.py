import pandas as pd
from pathlib import Path

INPUT  = "Export_KPI.csv"    # <--- jouw CSV-bestand
ENCOD  = "utf-8"        # evt. "latin-1" als UTF-8 niet werkt
SEP    = ","            # CSV-scheidingsteken in NL vaak ;  (anders ",")

COLUMN = "'id', 'name', 'description', 'category', 'component_count', 'active', 'actions'"        # kolom met bijv. "A,B,C"
if COLUMN not in df.columns:
    raise KeyError(f"Kolom '{COLUMN}' niet gevonden. Beschikbare kolommen: {list(df.columns)}")

# Splitsen op komma en spaties weghalen
new_cols = df[COLUMN].astype(str).str.split(',', expand=True).apply(lambda s: s.str.strip())
new_cols.columns = [f"{COLUMN}_{i+1}" for i in range(new_cols.shape[1])]

df = pd.concat([df, new_cols], axis=1)
SPLIT_DELIM = ","       # waarop je binnen de cel wilt splitsen (komma)

# 0) Controles
if not Path(INPUT).exists():
    raise FileNotFoundError(f"Kon '{INPUT}' niet vinden in: {Path.cwd()}")

# 1) Inlezen CSV (GEEN sheet_name hier!)
df = pd.read_csv(
    INPUT,
    sep=None,                  # autodetect ; , \t
    engine='python',           # nodig voor sep=None
    encoding='latin1',
    encoding_errors='replace', # (pandas >=2.0) twijfeltekens worden vervangen
    on_bad_lines='skip'        # kapotte regels overslaan
)
# Kolomnamen opschonen: spaties weg, BOM weg, lowercase
df.columns = (df.columns.astype(str)
              .str.replace('\ufeff', '', regex=False)  # BOM verwijderen
              .str.strip()
              .str.lower())

print("Kolommen:", list(df.columns))  # desnoods even checken

COLUMN = "'id', 'name', 'description, 'category', 'component_count', 'active', 'actions'"  # pas aan naar wat jij nodig hebt


if COLUMN not in df.columns:
    raise KeyError(f"Kolom '{COLUMN}' niet gevonden. Beschikbare kolommen: {list(df.columns)}")

# 2) Splitsen op LAATSTE komma (gebruik .str.split(..., n=1, ...) voor de eerste)
s = df[COLUMN].astype(str)

# Splits op de LAATSTE komma, ook als die er niet is
parts = s.str.rpartition(",")   # columns: 0=voor, 1=sep, 2=na

df["Voor_komma"] = parts[0].str.strip()
df["Na_komma"]   = parts[2].str.strip()

# 3) Wegschrijven (als CSV of Excel, kies wat je wilt)
df.to_excel("KPI_gesplitst.xlsx", index=False)
