import os

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('data/cleaned_garment_productivity.csv')

# Summary statistics
print(df.describe())

figures_dir = os.path.join(os.path.dirname(__file__), '..', 'reports', 'figures')
os.makedirs(figures_dir, exist_ok=True)

# Plot Styling Set කිරීම
sns.set_theme(style="whitegrid")
plt.rcParams['font.size'] = 10

print("Generating and saving individual plots...")

# ---------------------------------------------------------
# Figure 1: Target vs Actual Productivity Distribution
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.histplot(df['actual_productivity'], color='blue', kde=True, label='Actual')
sns.histplot(df['targeted_productivity'], color='orange', kde=True, label='Targeted')
plt.title('1. Target vs Actual Productivity Distribution', fontweight='bold')
plt.xlabel('Productivity')
plt.ylabel('Count')
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '01_target_vs_actual_distribution.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 2: Average Productivity by Department
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
dept_prod = df.groupby('department')['actual_productivity'].mean().reset_index()
sns.barplot(data=dept_prod, x='department', y='actual_productivity', palette='Blues_d')
plt.title('2. Average Productivity by Department', fontweight='bold')
plt.xlabel('Department')
plt.ylabel('Average Actual Productivity')
plt.ylim(0, 1)
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '02_productivity_by_department.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 3: Average Productivity by Team
# ---------------------------------------------------------
plt.figure(figsize=(10, 5))
team_order = df.groupby('team')['actual_productivity'].mean().sort_values(ascending=False).index
sns.barplot(data=df, x='team', y='actual_productivity', order=team_order, palette='viridis')
plt.title('3. Average Productivity by Team (Highest to Lowest)', fontweight='bold')
plt.xlabel('Team Number')
plt.ylabel('Average Actual Productivity')
plt.ylim(0, 1)
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '03_productivity_by_team.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 4: Overtime vs Productivity
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='over_time', y='actual_productivity', alpha=0.6, color='purple')
plt.title('4. Overtime Minutes vs Actual Productivity', fontweight='bold')
plt.xlabel('Overtime (Minutes)')
plt.ylabel('Actual Productivity')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '04_overtime_vs_productivity.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 5: Idle Time vs Productivity
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='idle_time', y='actual_productivity', alpha=0.6, color='red')
plt.title('5. Idle Time vs Actual Productivity', fontweight='bold')
plt.xlabel('Idle Time (Minutes)')
plt.ylabel('Actual Productivity')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '05_idle_time_vs_productivity.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 6: WIP vs Productivity
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='wip', y='actual_productivity', alpha=0.6, color='green')
plt.title('6. Work in Progress (WIP) vs Actual Productivity', fontweight='bold')
plt.xlabel('Work In Progress (WIP)')
plt.ylabel('Actual Productivity')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '06_wip_vs_productivity.png'), dpi=300)
plt.close()

# ---------------------------------------------------------
# Figure 7: Correlation Matrix Heatmap
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
sns.heatmap(df[numeric_cols].corr(), annot=True, fmt='.2f', cmap='coolwarm', linewidths=0.5)
plt.title('7. Correlation Matrix of Variables', fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, '07_correlation_matrix.png'), dpi=300)
plt.close()

print(f"All 7 plots successfully saved in: {figures_dir}")