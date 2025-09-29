import os
import pandas as pd 

# -------------------------------
# STEP 1: Load participant IDs from Excel
# -------------------------------
df = pd.read_excel("MIDUS_IDS_C3_R1.xlsx", skiprows=1)   # <-- EXCEL
MIDUS_3_IDs = df["M2ID"].dropna().astype(str).tolist()   # <-- EXCEL

# -------------------------------
# STEP 2: Define base directory where participant folders live
# -------------------------------
base_dir = "/Desktop/ExtremeSSD/MIDUS_Neuroimaging/M3_Neuroimaging"   # <-- DESKTOP

# -------------------------------
# STEP 3: Loop through each participant
# -------------------------------
for participant_ID in MIDUS_3_IDs:   
    # Folder name is "sub-{ID}"
    participant_dir = os.path.join(base_dir, f"sub-{participant_ID}")   # <-- DESKTOP
    
    if not os.path.isdir(participant_dir):
        print(f"❌ Participant folder not found: sub-{participant_ID}")
        continue
    
    # -------------------------------
    # STEP 4: Check for anat and func files
    # -------------------------------
    missing = []
    
    # 1. Check anat folder for file containing "T1w_brain"
    anat_dir = os.path.join(participant_dir, "anat")
    if not os.path.isdir(anat_dir):
        missing.append("anat folder missing")
    else:
        anat_files = os.listdir(anat_dir)
        if not any("T1w_brain" in f for f in anat_files):
            missing.append("T1w_brain file missing in anat")
    
    # 2. Check func folder for file containing "task-rest_bold"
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
