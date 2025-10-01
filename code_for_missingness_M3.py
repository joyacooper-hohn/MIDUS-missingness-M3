import os
import pandas as pd

# -------------------------------
# STEP 1: Load participant IDs from Excel
# -------------------------------

excel_path = "/Users/caseybrownlab/Desktop/Joya_MIDUS_Project/MIDUS_IDS_C3_R1.xlsx"

# ✅ Skip first row (descriptive header), use actual column names (M2ID, MRID)
df = pd.read_excel(excel_path, skiprows=1)

# Strip any whitespace from column names
df.columns = df.columns.str.strip()

# ✅ Use correct column name
id_column = "M2ID"

print("📄 Column names in Excel:")
print(df.columns.tolist())

# ✅ Drop NA, convert to int then to string
MIDUS_3_IDs = df[id_column].dropna().astype(int).astype(str).tolist()

print(f"✅ Loaded {len(MIDUS_3_IDs)} participant IDs.")
print("🔎 First few IDs:", MIDUS_3_IDs[:5])

# -------------------------------
# STEP 2: Define base directory
# -------------------------------
base_dir = "/Volumes/ExtremeSSD/MIDUS_Neuroimaging/M3_Neuroimaging"

# -------------------------------
# STEP 3: Loop through each participant
# -------------------------------
for participant_ID in MIDUS_3_IDs:   
    participant_dir = os.path.join(base_dir, f"sub-{participant_ID}")
    print(f"\n➡️ Checking: sub-{participant_ID} at {participant_dir}")

    if not os.path.isdir(participant_dir):
        print(f"❌ Participant folder not found: sub-{participant_ID}")
        continue

    # -------------------------------
    # STEP 4: Check anat and func files
    # -------------------------------
    missing = []

    # 1. Check anat folder
    anat_dir = os.path.join(participant_dir, "anat")
    if not os.path.isdir(anat_dir):
        missing.append("anat folder missing")
    else:
        anat_files = os.listdir(anat_dir)
        if not any("T1w_brain" in f for f in anat_files):
            missing.append("T1w_brain file missing in anat")

    # 2. Check func folder
    func_dir = os.path.join(participant_dir, "func")
    if not os.path.isdir(func_dir):
        missing.append("func folder missing")
    else:
        func_files = os.listdir(func_dir)
        if not any("task-rest_bold" in f for f in func_files):
            missing.append("task-rest_bold file missing in func")

    # -------------------------------
    # STEP 5: Report results
    # -------------------------------
    if missing:
        print(f"⚠️ Participant sub-{participant_ID} is missing: {', '.join(missing)}")
    else:
        print(f"✅ Participant sub-{participant_ID} has required files")
