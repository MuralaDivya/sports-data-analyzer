import pandas as pd
import os

print("📂 Checking folders...")

# Check folders
if not os.path.exists("player_profiles"):
    print("❌ player_profiles folder NOT found")
if not os.path.exists("player_performances"):
    print("❌ player_performances folder NOT found")

# Show files
print("\nFiles in player_profiles:", os.listdir("player_profiles"))
print("Files in player_performances:", os.listdir("player_performances"))

# Get file names automatically
profiles_file = os.listdir("player_profiles")[0]
performance_file = os.listdir("player_performances")[0]

profiles_path = f"player_profiles/{profiles_file}"
performance_path = f"player_performances/{performance_file}"

print("\n📄 Using files:")
print(profiles_path)
print(performance_path)

# Load data
profiles = pd.read_csv(profiles_path)
performance = pd.read_csv(performance_path)

print("\n✅ Files loaded successfully")

# Merge using player_id
df = pd.merge(performance, profiles, on="player_id")

print("\n📊 Columns available:\n", df.columns)

# -------------------------------
# SELECT REQUIRED COLUMNS (FIXED)
# -------------------------------
required_cols = ["player_name", "current_club_name", "goals", "assists"]
df = df[[col for col in required_cols if col in df.columns]]

# -------------------------------
# RENAME COLUMNS (SAFE)
# -------------------------------
df = df.rename(columns={
    "player_name": "Player",
    "current_club_name": "Team",
    "goals": "Goals",
    "assists": "Assists"
})

# -------------------------------
# CLEAN DATA
# -------------------------------
df = df.dropna()

# Group by player (sum stats)
df = df.groupby(["Player", "Team"]).sum().reset_index()

# Sort & limit
df = df.sort_values(by="Goals", ascending=False).head(200)

# Add sport column
df["Sport"] = "Football"

# Save cleaned file
df.to_csv("football_cleaned.csv", index=False)

print("\n🎉 DONE! football_cleaned.csv created successfully!")