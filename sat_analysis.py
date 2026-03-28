import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sat_study_log.csv')
df['date'] = pd.to_datetime(df['date'])

# Summary Stats
print(f"Total Study Time: {df['duration_min'].sum()} minutes")
print(f"Average Session: {df['duration_min'].mean():.1f} minutes")

# Visualization: Study Time per Day
df.groupby('date')['duration_min'].sum().plot(kind='line', marker='o', title='SAT Study Intensity (Sept-Oct 2024)')
plt.ylabel('Minutes')
plt.savefig('study_intensity.png')
print("Chart 'study_intensity.png' saved.")

# Visualization: Topic Distribution
df['topic'].value_counts().plot(kind='pie', autopct='%1.1f%%', title='Topic Breakdown')
plt.savefig('topic_distribution.png')
print("Chart 'topic_distribution.png' saved.")