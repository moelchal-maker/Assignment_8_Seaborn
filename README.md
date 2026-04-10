# Assignment 8: Seaborn Data Visualization

## Overview
This project demonstrates advanced data visualization using Python's Seaborn and Matplotlib libraries. It consists of two main analysis parts:
1. **Gym & Elementary School Partnership** - Analyzing the effects of diet and exercise on heart rate
2. **Planets Dataset Exploration** - Creating relational, distributional, and categorical visualizations

## Requirements
- Python 3.x
- pandas
- seaborn
- matplotlib

## Installation
```bash
pip install pandas seaborn matplotlib
```

## Running the Program
```bash
python3 Assignment8_Seaborn.py
```

The script generates 9 visualization PNG files in the Documents directory.

---

## Part 1: Gym Data Analysis

### Data Source
- File: `Exercise_Data.csv`
- Contains: Pulse measurements (1 min, 15 min, 30 min) for students across two diet types and three exercise activities

### Visualizations Generated
1. **heatmap_pulse.png** - Heatmap of average 30-minute pulse by diet and exercise kind
2. **boxplot_diet.png** - Boxplot showing pulse distributions across diet types
3. **boxplot_kind.png** - Boxplot showing pulse distributions across exercise types

### Key Findings & Conclusions for Elementary Students

**Diet Impact:**
- Students with low-fat diets show consistently lower resting heart rates (85-97 bpm) compared to high-fat diets (97-104 bpm)
- This demonstrates that healthy eating choices lead to better cardiovascular fitness

**Exercise Intensity:**
- Heart rate increases with exercise intensity: rest < walk < bike
- Walking increases pulse by ~15-25 bpm compared to rest
- Biking increases pulse by ~35-65 bpm compared to rest
- This shows that more intense exercise demands more from the heart

**Time Effect:**
- Heart rate continues to rise throughout the 30-minute period for all groups
- This indicates sustained cardiovascular effort and improving stamina over time

**Combined Effect:**
- Low-fat diet + appropriate exercise = optimal heart health
- The combination is more effective than diet or exercise alone

---

## Part 2: Planets Dataset Analysis

### Data Source
- Built-in Seaborn dataset: `planets`
- Contains: Exoplanet data with discovery methods, orbital periods, mass, distance, and year

### Visualizations Generated

#### Relational Plots (Show relationships between variables)
1. **scatter_mass_orbital.png** - Mass vs Orbital Period scatter plot colored by discovery method
   - Reveals positive correlation: more massive planets have longer orbital periods
   - Different colors show discovery method variations

2. **regplot_year_mass.png** - Year vs Mass with regression line
   - Tracks how planet masses have changed over discovery timeline
   - Shows trends in exoplanet detection capabilities

#### Distributional Plots (Show data distributions)
1. **hist_mass.png** - Histogram of planet masses with KDE curve
   - Most planets cluster at lower masses (< 10 Jupiter masses)
   - Shows frequency distribution and probability density

2. **boxplot_orbital.png** - Orbital period boxplot
   - Displays median, quartiles, and outliers
   - Shows wide range in orbital periods (269 days to 1000+ days)

#### Categorical Plots (Show comparisons across categories)
1. **countplot_method.png** - Count of planets by discovery method
   - Transit method dominates (most planets discovered)
   - Shows prevalence of different detection techniques

2. **boxplot_mass_method.png** - Mass distribution by discovery method
   - Different methods detect planets with varying mass ranges
   - Radial velocity and transit methods show different sensitivity

### Notable Insights for Elementary Students

**What the data tells us:**
- Scientists use different methods to discover planets, each with strengths and limitations
- The transit method is most successful because it can detect smaller, dimmer planets
- Massive planets are more likely to have distant orbits (gravitational physics)
- As technology improves, we can detect smaller and smaller planets

**Most informative visualizations:**
1. **scatter_mass_orbital.png** - Best shows the mass-orbital period relationship
2. **countplot_method.png** - Clearly demonstrates which detection methods are most effective

---

## Output Files

### Part 1 (Gym Data)
- `heatmap_pulse.png` - Heatmap visualization
- `boxplot_diet.png` - Diet comparison
- `boxplot_kind.png` - Exercise type comparison

### Part 2 (Planets Data)
- `scatter_mass_orbital.png` - Relational plot #1
- `regplot_year_mass.png` - Relational plot #2
- `hist_mass.png` - Distributional plot #1
- `boxplot_orbital.png` - Distributional plot #2
- `countplot_method.png` - Categorical plot #1
- `boxplot_mass_method.png` - Categorical plot #2

## Visualization Aesthetics
- Professional color palettes (coolwarm, viridis, Set2, Set3, pastel, muted)
- Seaborn whitegrid style for clean, readable backgrounds
- Optimized figure sizes (10x6 inches) for clarity
- Comprehensive titles, axis labels, and legends
- Annotated values on heatmap for precision
- Rotated axis labels to prevent overlap

## Notes
- FutureWarnings about deprecated `palette` parameter in Seaborn v0.13 can be safely ignored
- Plots save as PNG files for easy sharing and presentation
- All CSV data is realistic but fictional for educational purposes

## AI usage
- In the process of debugging the code and general usage of visual studio code
- In making the readme document for general formatting and ideas 

## Author
Mohamad El-Chal
Date: April 2026
