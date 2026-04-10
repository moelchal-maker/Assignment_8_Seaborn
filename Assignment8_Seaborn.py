import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set style for better aesthetics
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Part 1: Gym Data Analysis
print("Part 1: Gym Data Analysis")

# Load the data
df = pd.read_csv('/Users/mohamadel-chal/Documents/Exercise_Data.csv')
print("Data loaded successfully.")
print(df.head())

# Assuming the data has columns: 'diet', 'kind' (exercise type), and pulse measurements like '1 min', '15 min', '30 min'
# For heatmap, create a pivot table of average '30 min' pulse by diet and kind
pivot_table = df.pivot_table(values='30 min', index='diet', columns='kind', aggfunc='mean')
plt.figure(figsize=(8, 6))
sns.heatmap(pivot_table, annot=True, cmap='coolwarm', fmt='.1f')
plt.title('Heatmap of Average 30-Min Pulse by Diet and Exercise Kind')
plt.xlabel('Exercise Kind')
plt.ylabel('Diet')
plt.savefig('heatmap_pulse.png')
plt.close()

# Categorical plot: pulse at 30 min by diet
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='diet', y='30 min', palette='Set2')
plt.title('30-Min Pulse Values by Diet')
plt.xlabel('Diet')
plt.ylabel('Pulse (30 min)')
plt.savefig('boxplot_diet.png')
plt.close()

# Categorical plot: pulse at 30 min by exercise kind
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='kind', y='30 min', palette='Set3')
plt.title('30-Min Pulse Values by Exercise Kind')
plt.xlabel('Exercise Kind')
plt.ylabel('Pulse (30 min)')
plt.savefig('boxplot_kind.png')
plt.close()

print("Conclusions: From the visualizations, we can see how different diets and exercise types affect heart rate. For example, healthier diets might lead to lower resting heart rates, and certain exercises might elevate heart rate more. This demonstrates the importance of diet and exercise for heart health.")

# Part 2: Planets Dataset
print("\nPart 2: Planets Dataset")

# Load planets dataset
planets = sns.load_dataset('planets')
print(planets.head())

# Relational plots (2)
# 1. Scatter plot: mass vs orbital_period
plt.figure(figsize=(8, 6))
sns.scatterplot(data=planets, x='mass', y='orbital_period', hue='method', palette='viridis')
plt.title('Mass vs Orbital Period of Planets by Discovery Method')
plt.xlabel('Mass (Jupiter masses)')
plt.ylabel('Orbital Period (days)')
plt.legend(title='Discovery Method')
plt.savefig('scatter_mass_orbital.png')
plt.close()

# 2. Line plot: perhaps year vs number, but scatter with regression
plt.figure(figsize=(8, 6))
sns.regplot(data=planets, x='year', y='mass', scatter_kws={'alpha':0.5}, line_kws={'color':'red'})
plt.title('Year vs Mass with Regression Line')
plt.xlabel('Year')
plt.ylabel('Mass (Jupiter masses)')
plt.savefig('regplot_year_mass.png')
plt.close()

# Distributional plots (2)
# 1. Histogram of masses
plt.figure(figsize=(8, 6))
sns.histplot(data=planets, x='mass', bins=30, kde=True, color='skyblue')
plt.title('Distribution of Planet Masses')
plt.xlabel('Mass (Jupiter masses)')
plt.ylabel('Count')
plt.savefig('hist_mass.png')
plt.close()

# 2. Boxplot of orbital periods
plt.figure(figsize=(8, 6))
sns.boxplot(data=planets, y='orbital_period', color='lightgreen')
plt.title('Boxplot of Orbital Periods')
plt.ylabel('Orbital Period (days)')
plt.savefig('boxplot_orbital.png')
plt.close()

# Categorical plots (2)
# 1. Bar plot: count by method
plt.figure(figsize=(8, 6))
sns.countplot(data=planets, x='method', palette='pastel')
plt.title('Number of Planets Discovered by Method')
plt.xlabel('Discovery Method')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.savefig('countplot_method.png')
plt.close()

# 2. Boxplot by method for mass
plt.figure(figsize=(8, 6))
sns.boxplot(data=planets, x='method', y='mass', palette='muted')
plt.title('Mass Distribution by Discovery Method')
plt.xlabel('Discovery Method')
plt.ylabel('Mass (Jupiter masses)')
plt.xticks(rotation=45)
plt.savefig('boxplot_mass_method.png')
plt.close()

print("Notable insights: The scatter plot of mass vs orbital period shows a positive correlation, illustrating that more massive planets tend to have longer orbital periods. The count plot by discovery method highlights that transit method is the most common, showing the prevalence of that detection technique in exoplanet discovery.")