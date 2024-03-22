"""
BRFSS 2023 Data Visualization Script
Creates visualizations and maps for gender equity analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set style for professional visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

def load_cleaned_data(file_path='data/processed/brfss_2023_cleaned.csv'):
    """Load cleaned BRFSS data"""
    data_path = Path(file_path)
    if not data_path.exists():
        raise FileNotFoundError(f"Cleaned data file not found at {file_path}. Please run data_cleaning.py first.")
    return pd.read_csv(file_path)

def _calculate_rate(state_df, condition_col, condition_value, group_col='GENDER'):
    """Helper function to calculate rates by gender"""
    rates = {}
    for gender in ['Male', 'Female']:
        gender_df = state_df[state_df[group_col] == gender]
        if len(gender_df) > 0:
            count = (gender_df[condition_col] == condition_value).sum()
            rates[gender] = count / len(gender_df) * 100
        else:
            rates[gender] = np.nan
    return rates

def _format_axes(ax, xlabel, ylabel, title):
    """Helper function to format plot axes consistently"""
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

def plot_health_insurance_by_gender(df, save_path=None):
    """Create visualization of health insurance coverage by gender"""
    if 'HAS_HEALTH_INSURANCE' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping health insurance visualization.")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    sns.countplot(data=df, x='GENDER', hue='HAS_HEALTH_INSURANCE', ax=axes[0])
    _format_axes(axes[0], 'Gender', 'Count', 'Health Insurance Coverage by Gender (Count)')
    axes[0].legend(title='Has Health Insurance')
    
    health_pct = pd.crosstab(df['GENDER'], df['HAS_HEALTH_INSURANCE'], normalize='index') * 100
    health_pct.plot(kind='bar', stacked=True, ax=axes[1], color=['#e74c3c', '#2ecc71'])
    _format_axes(axes[1], 'Gender', 'Percentage (%)', 'Health Insurance Coverage by Gender (Percentage)')
    axes[1].legend(title='Has Health Insurance', labels=['No', 'Yes'])
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    return fig

def plot_employment_by_gender(df, save_path=None):
    """Create visualization of employment status by gender"""
    if 'EMPLOYED' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping employment visualization.")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    sns.countplot(data=df, x='GENDER', hue='EMPLOYED', ax=axes[0])
    _format_axes(axes[0], 'Gender', 'Count', 'Employment Status by Gender (Count)')
    axes[0].legend(title='Employment Status', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    emp_pct = pd.crosstab(df['GENDER'], df['EMPLOYED'], normalize='index') * 100
    emp_pct.plot(kind='bar', ax=axes[1], color=['#3498db', '#e74c3c', '#95a5a6'])
    _format_axes(axes[1], 'Gender', 'Percentage (%)', 'Employment Status by Gender (Percentage)')
    axes[1].legend(title='Employment Status')
    axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    return fig

def _get_state_metrics(df):
    """Helper function to calculate state-level metrics"""
    state_data = []
    for state in df['STATE_NAME'].unique():
        state_df = df[df['STATE_NAME'] == state]
        metrics = {'State': state}
        
        if 'HAS_HEALTH_INSURANCE' in state_df.columns:
            health_rates = _calculate_rate(state_df, 'HAS_HEALTH_INSURANCE', 'Yes')
            metrics.update({f'{k}_Health_Insurance_Rate': v for k, v in health_rates.items()})
        
        if 'EMPLOYED' in state_df.columns:
            emp_rates = _calculate_rate(state_df, 'EMPLOYED', 'Employed')
            metrics.update({f'{k}_Employment_Rate': v for k, v in emp_rates.items()})
        
        state_data.append(metrics)
    return pd.DataFrame(state_data)

def plot_state_comparison(df, save_path=None):
    """Create state-level comparison visualization (Gulf South focus)"""
    if 'STATE_NAME' not in df.columns or 'GENDER' not in df.columns:
        print("Required columns not found. Skipping state comparison visualization.")
        return
    
    state_df_viz = _get_state_metrics(df)
    
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    x = np.arange(len(state_df_viz))
    width = 0.35
    
    # Health insurance by state
    if 'Male_Health_Insurance_Rate' in state_df_viz.columns:
        axes[0].bar(x - width/2, state_df_viz['Male_Health_Insurance_Rate'], width, 
                   label='Male', color='#3498db', alpha=0.8)
        axes[0].bar(x + width/2, state_df_viz['Female_Health_Insurance_Rate'], width, 
                   label='Female', color='#e91e63', alpha=0.8)
        _format_axes(axes[0], 'State', 'Health Insurance Rate (%)', 
                    'Health Insurance Coverage Rate by Gender and State')
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(state_df_viz['State'], rotation=45, ha='right')
        axes[0].legend()
        axes[0].set_ylim([0, 100])
    
    # Employment by state
    if 'Male_Employment_Rate' in state_df_viz.columns:
        axes[1].bar(x - width/2, state_df_viz['Male_Employment_Rate'], width, 
                   label='Male', color='#3498db', alpha=0.8)
        axes[1].bar(x + width/2, state_df_viz['Female_Employment_Rate'], width, 
                   label='Female', color='#e91e63', alpha=0.8)
        _format_axes(axes[1], 'State', 'Employment Rate (%)', 
                    'Employment Rate by Gender and State')
        axes[1].set_xticks(x)
        axes[1].set_xticklabels(state_df_viz['State'], rotation=45, ha='right')
        axes[1].legend()
        axes[1].set_ylim([0, 100])
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    return fig

def plot_gender_gaps(df, save_path=None):
    """Visualize gender gaps across different metrics"""
    if 'STATE_NAME' not in df.columns:
        print("Required columns not found. Skipping gender gap visualization.")
        return
    
    state_df_viz = _get_state_metrics(df)
    gap_df = pd.DataFrame({
        'State': state_df_viz['State'],
        'Health_Insurance_Gap': state_df_viz.get('Female_Health_Insurance_Rate', 0) - 
                               state_df_viz.get('Male_Health_Insurance_Rate', 0),
        'Employment_Gap': state_df_viz.get('Female_Employment_Rate', 0) - 
                         state_df_viz.get('Male_Employment_Rate', 0)
    })
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    for idx, metric in enumerate(['Health_Insurance_Gap', 'Employment_Gap']):
        colors = ['green' if x >= 0 else 'red' for x in gap_df[metric]]
        axes[idx].barh(gap_df['State'], gap_df[metric], color=colors, alpha=0.7)
        axes[idx].axvline(x=0, color='black', linestyle='--', linewidth=1)
        _format_axes(axes[idx], 'Gender Gap (Female - Male, percentage points)', 'State',
                    f'{metric.replace("_", " ").title()} by State')
        axes[idx].grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    return fig

def create_all_visualizations(df):
    """Generate all visualizations and save to outputs directory"""
    output_dir = Path('outputs/figures')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("Generating visualizations...")
    visualizations = [
        ('health_insurance_by_gender.png', plot_health_insurance_by_gender, 
         '1. Creating health insurance by gender visualization...'),
        ('employment_by_gender.png', plot_employment_by_gender,
         '2. Creating employment by gender visualization...'),
        ('state_comparison.png', plot_state_comparison,
         '3. Creating state comparison visualization...'),
        ('gender_gaps_by_state.png', plot_gender_gaps,
         '4. Creating gender gap visualization...')
    ]
    
    for filename, plot_func, message in visualizations:
        print(f"\n{message}")
        plot_func(df, save_path=output_dir / filename)
    
    print("\n" + "="*60)
    print("All visualizations saved to:", output_dir)
    print("="*60)

if __name__ == "__main__":
    try:
        df = load_cleaned_data()
        create_all_visualizations(df)
        print("\n[SUCCESS] Visualization generation completed successfully!")
    except Exception as e:
        print(f"\n[ERROR] Error: {e}")
        import traceback
        traceback.print_exc()
