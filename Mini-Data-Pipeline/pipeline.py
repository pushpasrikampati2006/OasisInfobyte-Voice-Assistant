import pandas as pd
import sqlite3

# 1. EXTRACT
data = {
    'name': ['Pushpa', 'Sai', 'bunny', None, 'Pushpa'],
    'salary': [5000, None, 2000, 7000, 5000],
    'department': ['Data', 'Python', 'Data', 'AI', 'Data']
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)

# 2. TRANSFORM - Cleaning
df = df.dropna()
df = df.drop_duplicates()
print("\nCleaned Data:")
print(df)

# 3. LOAD - SQL lo ki save
conn = sqlite3.connect('company.db')
df.to_sql('employees', conn, if_exists='replace', index=False)
print("\nPipeline Success! Data saved to company.db")

result = pd.read_sql("SELECT * FROM employees", conn)
print(result)