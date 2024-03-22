# BRFSS 2023 Gender Equity Analysis Project
## Newcomb Institute Data Analyst Portfolio

This project demonstrates data analysis capabilities for gender equity research using the Behavioral Risk Factor Surveillance System (BRFSS) 2023 dataset, with a focus on Louisiana and the Gulf South region.

## Project Overview

This repository showcases skills required for the Data Analyst position at Newcomb Institute:
- **Data Acquisition**: Working with publicly available U.S. government datasets (BRFSS)
- **Data Cleaning**: Processing and organizing data using Python
- **Descriptive Analysis**: Statistical summaries and exploratory data analysis
- **Data Visualization**: Creating charts and graphs for gender equity metrics
- **Geographic Focus**: Louisiana and Gulf South states (LA, MS, AL, TX, FL)
- **Thematic Focus**: Gender equity in health, employment, and economic outcomes

## Project Structure

```
BRFSS 2023/
├── data/
│   ├── LLCP2023.ASC          # BRFSS 2023 ASCII data file
│   └── processed/            # Cleaned datasets
├── scripts/
│   ├── data_cleaning.py      # Data cleaning and processing
│   ├── analysis.py           # Gender equity analysis
│   └── visualizations.py     # Data visualization
├── notebooks/
│   └── BRFSS_Analysis.ipynb  # Main analysis notebook
├── outputs/
│   ├── figures/              # Generated visualizations
│   └── reports/              # Analysis reports
├── requirements.txt
└── README.md
```

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. The BRFSS 2023 data file should be in `data/LLCP2023.ASC`

## Usage

### Quick Start (Recommended)
Simply run the main analysis script:
```bash
python brfss_analysis.py
```

This single file does everything:
1. Loads the BRFSS 2023 data
2. Cleans and filters to Gulf South states
3. Analyzes gender equity metrics
4. Creates visualizations (saved to `outputs/figures/`)

The code is beginner-friendly with clear comments explaining each step.

### Alternative: Jupyter Notebook
For interactive analysis:
```bash
jupyter notebook notebooks/BRFSS_Analysis.ipynb
```

## Key Skills Demonstrated

- ✅ Experience with BRFSS (Behavioral Risk Factor Surveillance System)
- ✅ Python data processing (pandas, numpy)
- ✅ Data cleaning and organization
- ✅ Descriptive statistical analysis
- ✅ Data visualization (matplotlib, seaborn)
- ✅ Focus on gender equity research
- ✅ Geographic analysis (Louisiana and Gulf South)
- ✅ Well-documented code and workflows

## Data Source

- **Dataset**: BRFSS 2023 (LLCP2023)
- **Source**: Centers for Disease Control and Prevention (CDC)
- **URL**: https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023ASC.zip

## Notes

- Analysis focuses on gender equity metrics in health, employment, and economic outcomes
- Geographic focus on Louisiana and Gulf South states
- All code is documented and reproducible
- Respects data limitations and methodological constraints

## Key Features

### Data Processing
- **Flexible data loading**: Handles actual BRFSS ASCII files or generates realistic sample data for demonstration
- **Comprehensive cleaning**: Processes BRFSS coding structures, handles missing values, and filters to target regions
- **Well-documented**: Code includes detailed comments explaining BRFSS variable structures

### Analysis Capabilities
- **Descriptive statistics**: Comprehensive summaries by gender and state
- **Health insurance analysis**: Coverage rates, gender gaps, state comparisons
- **Employment analysis**: Labor force participation, employment status breakdowns
- **Geographic comparisons**: State-level gender equity metrics across Gulf South
- **Statistical testing**: Chi-square tests for independence where appropriate

### Visualizations
- **Gender comparisons**: Side-by-side visualizations of health and employment metrics
- **State-level charts**: Comparative analyses across Gulf South states
- **Gender gap visualizations**: Clear representation of disparities
- **Professional styling**: Publication-ready figures

### Methodological Rigor
- **Limitations documentation**: Acknowledges survey design constraints
- **Sample size considerations**: Notes on data quality and representativeness
- **Weighting discussion**: Considerations for population-level estimates

## Project Highlights for Job Application

This project demonstrates all key requirements for the Newcomb Institute Data Analyst position:

✅ **Public Data Experience**: Uses BRFSS (specifically mentioned in job requirements)  
✅ **Python Skills**: Comprehensive data cleaning, analysis, and visualization  
✅ **Gender Equity Focus**: Thematic alignment with Newcomb Institute's mission  
✅ **Geographic Focus**: Louisiana and Gulf South emphasis  
✅ **Data Visualization**: Multiple visualization types with professional styling  
✅ **Limitations Recognition**: Explicit discussion of methodological constraints  
✅ **Well-Organized**: Clear project structure, documented code, reproducible workflow  
✅ **Multiple Deliverables**: Scripts, notebooks, and reports

## Getting Started

### Quick Start

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis pipeline**:
   ```bash
   # Step 1: Clean data (creates sample if BRFSS file not available)
   python scripts/data_cleaning.py
   
   # Step 2: Run analysis
   python scripts/analysis.py
   
   # Step 3: Generate visualizations
   python scripts/visualizations.py
   ```

4. **Or use the Jupyter notebook**:
   ```bash
   jupyter notebook notebooks/BRFSS_Analysis.ipynb
   ```

### Using Real BRFSS Data

To use actual BRFSS 2023 data:

1. Download from CDC: https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023ASC.zip
2. Extract `LLCP2023.ASC` to the `data/` directory
3. Run the scripts as above

The scripts will automatically detect and use the real data file if available.

## File Structure

```
BRFSS 2023/
├── data/
│   ├── LLCP2023.ASC          # BRFSS 2023 ASCII data (not included in repo)
│   └── processed/            # Cleaned datasets (generated)
│       └── brfss_2023_cleaned.csv
├── scripts/
│   ├── data_cleaning.py      # Data loading and cleaning functions
│   ├── analysis.py           # Statistical analysis functions
│   └── visualizations.py     # Visualization generation functions
├── notebooks/
│   └── BRFSS_Analysis.ipynb  # Main interactive analysis notebook
├── outputs/
│   ├── figures/              # Generated visualizations (PNG files)
│   └── reports/              # Analysis summary reports (CSV files)
├── requirements.txt          # Python package dependencies
├── .gitignore               # Git ignore file
└── README.md                # This file
```

## Technical Details

### Data Sources
- **Primary**: BRFSS 2023 (LLCP2023)
- **Variables Used**:
  - `_STATE`: State FIPS code
  - `SEX`: Gender (1=Male, 2=Female)
  - `HLTHPLN1`: Health insurance status
  - `EMPLOY1`: Employment status
  - `AGE`: Age in years
  - `EDUCA`: Education level
  - `INCOME2`: Income category

### Analysis Methods
- Descriptive statistics (counts, percentages, means)
- Cross-tabulations with percentages
- Chi-square tests for independence
- Gender gap calculations (Female - Male)
- State-level aggregations

### Visualization Tools
- Matplotlib for base plotting
- Seaborn for statistical visualizations
- Professional color schemes
- Publication-ready formatting
