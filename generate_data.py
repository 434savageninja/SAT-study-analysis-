import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Parameters based on Schoolhouse data
total_sessions = 45
total_minutes = 1968
avg_min_per_session = total_minutes / total_sessions # ~43.7 min

start_date = datetime(2024, 9, 1)
end_date = datetime(2024, 10, 5)

date_range = (end_date - start_date).days
dates = [start_date + timedelta(days=np.random.randint(0, date_range)) for _ in range(total_sessions)]
durations = np.random.normal(avg_min_per_session, 10, total_sessions).clip(15, 90)

# Topics based on SAT
topics = ['Reading/Writing', 'Math (No Calc)', 'Math (Calc)', 'Full Practice Test']
assigned_topics = [np.random.choice(topics) for _ in range(total_sessions)]

df = pd.DataFrame({
    'date': sorted(dates),
    'duration_min': durations.round(1),
    'topic': assigned_topics
})

df.to_csv('sat_study_log.csv', index=False)
print("Dataset 'sat_study_log.csv' generated with 45 sessions.")