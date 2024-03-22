"""
BRFSS 2023 Gender Equity Analysis
A simple, beginner-friendly data analysis project

This script:
1. Loads BRFSS 2023 health survey data
2. Cleans and filters the data
3. Analyzes gender differences in health insurance and employment
4. Creates visualizations

Run: python brfss_analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set up nice-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Define Gulf South states we're interested in
GULF_SOUTH_STATES = {
    1: 'Alabama',
    12: 'Florida', 
    22: 'Louisiana',
    28: 'Mississippi',
    48: 'Texas'
}

print("="*70)
print("BRFSS 2023 GENDER EQUITY ANALYSIS")
print("="*70)

# ============================================================================
# STEP 1: LOAD THE DATA
# ============================================================================
print("\n[STEP 1] Loading data from BRFSS 2023 file...")

data_file = Path('data/LLCP2023.ASC')
rows = []

# Read the fixed-width format file line by line
with open(data_file, 'r', encoding='latin-1') as f:
    for i, line in enumerate(f):
        if i >= 100000:  # Use first 100,000 rows (change this to None for full dataset)
            break
        if len(line) >= 200:
            # Extract key variables from fixed positions
            rows.append({
                'State': line[0:2].strip(),      # Positions 1-2: State code
                'Gender': line[87:88].strip(),   # Position 88: Gender (1=Male, 2=Female)
                'Insurance': line[102:104].strip(),  # Health insurance status
                'Employment': line[135:137].strip()  # Employment status
            })

# Convert to pandas DataFrame (like a spreadsheet)
df = pd.DataFrame(rows)
print(f"   Loaded {len(df):,} rows of data")

# ============================================================================
# STEP 2: CLEAN THE DATA
# ============================================================================
print("\n[STEP 2] Cleaning and filtering data...")

# Convert state code to number and filter to Gulf South states
df['State'] = pd.to_numeric(df['State'], errors='coerce')
df = df[df['State'].isin(GULF_SOUTH_STATES.keys())].copy()
print(f"   Filtered to Gulf South states: {len(df):,} observations")

# Add state names
df['State_Name'] = df['State'].map(GULF_SOUTH_STATES)

# Clean gender: 1 = Male, 2 = Female
df['Gender'] = pd.to_numeric(df['Gender'], errors='coerce')
df = df[df['Gender'].isin([1, 2])].copy()  # Keep only valid gender codes
df['Gender'] = df['Gender'].map({1: 'Male', 2: 'Female'})
print(f"   After gender filtering: {len(df):,} observations")
print(f"   Gender breakdown: {df['Gender'].value_counts().to_dict()}")

# Clean health insurance: 1 = Yes, 2 = No
df['Insurance'] = pd.to_numeric(df['Insurance'], errors='coerce')
df['Has_Insurance'] = df['Insurance'].map({1: 'Yes', 2: 'No'})
insurance_data = df[df['Insurance'].isin([1, 2])].copy()  # Only rows with valid insurance data
print(f"   Valid health insurance responses: {len(insurance_data):,}")

# Clean employment: 1-2 = Employed, 3-4 = Unemployed, 5-8 = Not in labor force
df['Employment'] = pd.to_numeric(df['Employment'], errors='coerce')
df['Employment_Status'] = df['Employment'].apply(
    lambda x: 'Employed' if x in [1, 2] else 
              ('Unemployed' if x in [3, 4] else 
               ('Not in Labor Force' if pd.notna(x) and x in [5, 6, 7, 8] else None))
)

# ============================================================================
# STEP 3: ANALYZE THE DATA
# ============================================================================
print("\n[STEP 3] Analyzing gender equity metrics...")

# Health insurance by gender
print("\n--- Health Insurance Coverage by Gender ---")
health_table = pd.crosstab(insurance_data['Gender'], insurance_data['Has_Insurance'], 
                          normalize='index') * 100
print(health_table.round(1))

# Employment by gender  
print("\n--- Employment Status by Gender ---")
emp_table = pd.crosstab(df['Gender'], df['Employment_Status'], normalize='index') * 100
print(emp_table.round(1))

# State-level analysis
print("\n--- State-Level Summary ---")
state_results = []
for state_name in df['State_Name'].unique():
    state_df = df[df['State_Name'] == state_name]
    state_insurance = insurance_data[insurance_data['State_Name'] == state_name]
    
    # Calculate percentages
    male_insurance = (state_insurance[state_insurance['Gender'] == 'Male']['Has_Insurance'] == 'Yes').mean() * 100
    female_insurance = (state_insurance[state_insurance['Gender'] == 'Female']['Has_Insurance'] == 'Yes').mean() * 100
    male_employment = (state_df[state_df['Gender'] == 'Male']['Employment_Status'] == 'Employed').mean() * 100
    female_employment = (state_df[state_df['Gender'] == 'Female']['Employment_Status'] == 'Employed').mean() * 100
    
    state_results.append({
        'State': state_name,
        'Male_Insurance': male_insurance,
        'Female_Insurance': female_insurance,
        'Male_Employment': male_employment,
        'Female_Employment': female_employment
    })

summary = pd.DataFrame(state_results)
print(summary.round(1))

# Highlight Louisiana
if 'Louisiana' in summary['State'].values:
    la = summary[summary['State'] == 'Louisiana'].iloc[0]
    print("\n--- Louisiana Highlights ---")
    print(f"Female health insurance: {la['Female_Insurance']:.1f}%")
    print(f"Male health insurance: {la['Male_Insurance']:.1f}%")
    print(f"Female employment: {la['Female_Employment']:.1f}%")
    print(f"Male employment: {la['Male_Employment']:.1f}%")

# ============================================================================
# STEP 4: CREATE VISUALIZATIONS
# ============================================================================
print("\n[STEP 4] Creating visualizations...")

# Create output folder
output_folder = Path('outputs/figures')
output_folder.mkdir(parents=True, exist_ok=True)

# Plot 1: Health Insurance by Gender
fig, ax = plt.subplots(figsize=(10, 6))
health_pct = pd.crosstab(insurance_data['Gender'], insurance_data['Has_Insurance'], 
                        normalize='index') * 100
health_pct.plot(kind='bar', stacked=True, ax=ax, color=['#e74c3c', '#2ecc71'])
ax.set_title('Health Insurance Coverage by Gender', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Gender', fontsize=12)
ax.set_ylabel('Percentage (%)', fontsize=12)
ax.legend(title='Has Insurance', labels=['No', 'Yes'])
ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
plt.tight_layout()
plt.savefig(output_folder / 'health_insurance.png', dpi=300, bbox_inches='tight')
print("   [OK] Saved: health_insurance.png")
plt.close()

# Plot 2: Employment by Gender
fig, ax = plt.subplots(figsize=(10, 6))
emp_pct = pd.crosstab(df['Gender'], df['Employment_Status'], normalize='index') * 100
emp_pct.plot(kind='bar', ax=ax, color=['#3498db', '#e74c3c', '#95a5a6'])
ax.set_title('Employment Status by Gender', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Gender', fontsize=12)
ax.set_ylabel('Percentage (%)', fontsize=12)
ax.legend(title='Employment Status')
ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
plt.tight_layout()
plt.savefig(output_folder / 'employment.png', dpi=300, bbox_inches='tight')
print("   [OK] Saved: employment.png")
plt.close()

# Plot 3: State Comparison
fig, axes = plt.subplots(2, 1, figsize=(12, 10))
x = np.arange(len(summary))
width = 0.35

# Health insurance by state
axes[0].bar(x - width/2, summary['Male_Insurance'], width, label='Male', 
           color='#3498db', alpha=0.8)
axes[0].bar(x + width/2, summary['Female_Insurance'], width, label='Female', 
           color='#e91e63', alpha=0.8)
axes[0].set_title('Health Insurance Coverage by Gender and State', 
                 fontsize=14, fontweight='bold')
axes[0].set_ylabel('Coverage Rate (%)', fontsize=12)
axes[0].set_xticks(x)
axes[0].set_xticklabels(summary['State'], rotation=45, ha='right')
axes[0].legend()
axes[0].grid(axis='y', alpha=0.3)
axes[0].set_ylim([0, 100])

# Employment by state
axes[1].bar(x - width/2, summary['Male_Employment'], width, label='Male', 
           color='#3498db', alpha=0.8)
axes[1].bar(x + width/2, summary['Female_Employment'], width, label='Female', 
           color='#e91e63', alpha=0.8)
axes[1].set_title('Employment Rate by Gender and State', 
                 fontsize=14, fontweight='bold')
axes[1].set_xlabel('State', fontsize=12)
axes[1].set_ylabel('Employment Rate (%)', fontsize=12)
axes[1].set_xticks(x)
axes[1].set_xticklabels(summary['State'], rotation=45, ha='right')
axes[1].legend()
axes[1].grid(axis='y', alpha=0.3)
axes[1].set_ylim([0, 100])

plt.tight_layout()
plt.savefig(output_folder / 'state_comparison.png', dpi=300, bbox_inches='tight')
print("   [OK] Saved: state_comparison.png")
plt.close()

# ============================================================================
# DONE!
# ============================================================================
print("\n" + "="*70)
print("ANALYSIS COMPLETE!")
print("="*70)
print(f"\nAll visualizations saved to: {output_folder}")
print("\nSummary:")
print(f"- Analyzed {len(df):,} observations from Gulf South states")
print(f"- Compared health insurance and employment by gender")
print(f"- Created 3 visualization files")
