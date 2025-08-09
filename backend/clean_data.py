import pandas as pd

# Load the original dataset
df = pd.read_csv("fake_job_postings.csv")

# Keep only necessary columns and drop missing ones
df_clean = df[['description', 'fraudulent']].dropna()

# Rename columns for simplicity
df_clean = df_clean.rename(columns={'description': 'text', 'fraudulent': 'label'})
df_clean['label'] = df_clean['label'].astype(int)

# Optional: use a smaller sample for quick testing
df_sampled = pd.concat([
    df_clean[df_clean['label'] == 1].sample(n=500, random_state=42),  # 500 scams
    df_clean[df_clean['label'] == 0].sample(n=500, random_state=42)   # 500 real
])

# Save to job_data.csv
df_sampled.to_csv("job_data.csv", index=False)

print("✅ Cleaned dataset saved as job_data.csv ({} rows)".format(len(df_sampled)))
