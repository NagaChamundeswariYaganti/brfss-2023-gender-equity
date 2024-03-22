"""
BRFSS 2023 Gender Equity Analysis Script
Performs descriptive analyses focusing on gender equity in health, employment, and economic outcomes
"""

import pandas as pd
import numpy as np
from pathlib import Path
import scipy.stats as stats

def load_cleaned_data(file_path='data/processed/brfss_2023_cleaned.csv'):
    """
    Load cleaned BRFSS data
    """
    data_path = Path(file_path)
    if not data_path.exists():
        raise FileNotFoundError(f"Cleaned data file not found at {file_path}. Please run data_cleaning.py first.")
    
    df = pd.read_csv(data_path)
    print(f"Loaded {len(df):,} observations from cleaned dataset")
    return df

def gender_health_insurance_analysis(df):
    """
    Analyze health insurance coverage by gender
    """
    print("\n" + "="*60)
    print("HEALTH INSURANCE COVERAGE BY GENDER")
    print("="*60)
    
    if 'HAS_HEALTH_INSURANCE' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping health insurance analysis.")
        return None
    
    # Cross-tabulation
    health_insurance_cross = pd.crosstab(
        df['GENDER'], 
        df['HAS_HEALTH_INSURANCE'],
        margins=True,
        normalize='index'
    )
    
    print("\nHealth Insurance Coverage by Gender (Percentages):")
    print(health_insurance_cross.round(3) * 100)
    
    # Statistical test (Chi-square)
    contingency_table = pd.crosstab(df['GENDER'], df['HAS_HEALTH_INSURANCE'])
    chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)
    
    print(f"\nChi-square test for independence:")
    print(f"  Chi-square statistic: {chi2:.4f}")
    print(f"  p-value: {p_value:.4f}")
    print(f"  Degrees of freedom: {dof}")
    
    if p_value < 0.05:
        print("  Result: Significant difference in health insurance coverage by gender (p < 0.05)")
    else:
        print("  Result: No significant difference in health insurance coverage by gender (p >= 0.05)")
    
    return health_insurance_cross

def gender_employment_analysis(df):
    """
    Analyze employment status by gender
    """
    print("\n" + "="*60)
    print("EMPLOYMENT STATUS BY GENDER")
    print("="*60)
    
    if 'EMPLOYMENT_STATUS' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping employment analysis.")
        return None
    
    # Employment status distribution
    employment_cross = pd.crosstab(
        df['GENDER'],
        df['EMPLOYMENT_STATUS'],
        margins=True,
        normalize='index'
    )
    
    print("\nEmployment Status by Gender (Percentages):")
    print(employment_cross.round(3) * 100)
    
    # Simplified employment (Employed/Unemployed/Not in Labor Force)
    if 'EMPLOYED' in df.columns:
        employment_simple_cross = pd.crosstab(
            df['GENDER'],
            df['EMPLOYED'],
            margins=True,
            normalize='index'
        )
        
        print("\nSimplified Employment Status by Gender (Percentages):")
        print(employment_simple_cross.round(3) * 100)
        
        # Statistical test
        contingency_table = pd.crosstab(df['GENDER'], df['EMPLOYED'])
        chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)
        
        print(f"\nChi-square test for independence:")
        print(f"  Chi-square statistic: {chi2:.4f}")
        print(f"  p-value: {p_value:.4f}")
        
        if p_value < 0.05:
            print("  Result: Significant difference in employment status by gender (p < 0.05)")
        else:
            print("  Result: No significant difference in employment status by gender (p >= 0.05)")
        
        return employment_simple_cross
    
    return employment_cross

def _calculate_rate_by_gender(state_df, condition_col, condition_value):
    """Helper function to calculate rates by gender"""
    filtered = state_df[state_df[condition_col] == condition_value].groupby('GENDER').size()
    total = state_df.groupby('GENDER').size()
    return (filtered / total * 100).round(2)

def state_level_gender_analysis(df):
    """Analyze gender equity metrics by state (Gulf South focus)"""
    print("\n" + "="*60)
    print("GENDER EQUITY METRICS BY STATE (GULF SOUTH)")
    print("="*60)
    
    if 'STATE_NAME' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping state-level analysis.")
        return None
    
    state_analysis = []
    for state in df['STATE_NAME'].unique():
        state_df = df[df['STATE_NAME'] == state]
        gender_counts = state_df['GENDER'].value_counts()
        
        state_results = {
            'State': state,
            'Total_Observations': len(state_df),
            'Male_Count': gender_counts.get('Male', 0),
            'Female_Count': gender_counts.get('Female', 0),
        }
        
        # Calculate rates
        if 'HAS_HEALTH_INSURANCE' in state_df.columns:
            health_rate = _calculate_rate_by_gender(state_df, 'HAS_HEALTH_INSURANCE', 'Yes')
            state_results['Male_Health_Insured_Pct'] = health_rate.get('Male', np.nan)
            state_results['Female_Health_Insured_Pct'] = health_rate.get('Female', np.nan)
            if not pd.isna(state_results['Male_Health_Insured_Pct']) and not pd.isna(state_results['Female_Health_Insured_Pct']):
                state_results['Health_Insurance_Gender_Gap'] = (state_results['Female_Health_Insured_Pct'] - 
                                                               state_results['Male_Health_Insured_Pct'])
        
        if 'EMPLOYED' in state_df.columns:
            emp_rate = _calculate_rate_by_gender(state_df, 'EMPLOYED', 'Employed')
            state_results['Male_Employment_Rate_Pct'] = emp_rate.get('Male', np.nan)
            state_results['Female_Employment_Rate_Pct'] = emp_rate.get('Female', np.nan)
            if not pd.isna(state_results['Male_Employment_Rate_Pct']) and not pd.isna(state_results['Female_Employment_Rate_Pct']):
                state_results['Employment_Gender_Gap'] = (state_results['Female_Employment_Rate_Pct'] - 
                                                         state_results['Male_Employment_Rate_Pct'])
        
        state_analysis.append(state_results)
    
    state_summary = pd.DataFrame(state_analysis)
    print("\nState-Level Gender Equity Summary:")
    print(state_summary.to_string(index=False))
    
    # Highlight Louisiana
    if 'Louisiana' in state_summary['State'].values:
        la_data = state_summary[state_summary['State'] == 'Louisiana'].iloc[0]
        print("\n" + "-"*60)
        print("LOUISIANA HIGHLIGHTS:")
        print("-"*60)
        print(f"Total observations: {la_data['Total_Observations']:,}")
        for metric in ['Health_Insurance', 'Employment']:
            for gender in ['Female', 'Male']:
                col = f'{gender}_{metric}_Rate_Pct' if metric == 'Employment' else f'{gender}_Health_Insured_Pct'
                if col in la_data and not pd.isna(la_data[col]):
                    print(f"{gender.lower()} {metric.lower().replace('_', ' ')} rate: {la_data[col]:.2f}%")
            gap_col = f'{metric}_Gender_Gap'
            if gap_col in la_data and not pd.isna(la_data[gap_col]):
                print(f"{metric.replace('_', ' ').lower()} gender gap: {la_data[gap_col]:.2f} percentage points")
    
    return state_summary

def descriptive_statistics(df):
    """Generate comprehensive descriptive statistics"""
    print("\n" + "="*60)
    print("DESCRIPTIVE STATISTICS")
    print("="*60)
    
    print(f"\nTotal observations: {len(df):,}")
    print(f"Number of states: {df['STATE_NAME'].nunique() if 'STATE_NAME' in df.columns else 'N/A'}")
    
    for col, label in [('GENDER', 'Gender distribution'), ('STATE_NAME', 'Observations by state')]:
        if col in df.columns:
            print(f"\n{label}:")
            counts = df[col].value_counts()
            print(counts)
            if col == 'GENDER':
                print((counts / len(df) * 100).round(2))
    
    if 'AGE' in df.columns:
        print(f"\nAge statistics:")
        print(df['AGE'].describe())
    
    return df.describe()

def generate_analysis_report(df):
    """
    Generate comprehensive analysis report
    """
    print("\n" + "="*80)
    print("BRFSS 2023 GENDER EQUITY ANALYSIS REPORT")
    print("="*80)
    
    # Descriptive statistics
    desc_stats = descriptive_statistics(df)
    
    # Health insurance analysis
    health_results = gender_health_insurance_analysis(df)
    
    # Employment analysis
    employment_results = gender_employment_analysis(df)
    
    # State-level analysis
    state_results = state_level_gender_analysis(df)
    
    # Save results
    output_dir = Path('outputs/reports')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if state_results is not None:
        state_results.to_csv(output_dir / 'state_level_summary.csv', index=False)
        print(f"\n[SUCCESS] State-level summary saved to: {output_dir / 'state_level_summary.csv'}")
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    
    return {
        'descriptive_stats': desc_stats,
        'health_insurance': health_results,
        'employment': employment_results,
        'state_level': state_results
    }

if __name__ == "__main__":
    try:
        # Load cleaned data
        df = load_cleaned_data()
        
        # Generate comprehensive analysis
        results = generate_analysis_report(df)
        
        print("\n[SUCCESS] Analysis completed successfully!")
        
    except Exception as e:
        print(f"\n[ERROR] Error: {e}")
        import traceback
        traceback.print_exc()
