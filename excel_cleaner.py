import pandas as pd

# Read Excel
df = pd.read_excel('input.xlsx')

# Drop completely empty rows and columns
df.dropna(how='all', inplace=True)
df.dropna(axis=1, how='all', inplace=True)

# Fill missing headers if any
df.columns = [f'Column_{i}' if col.startswith('Unnamed') else col for i, col in enumerate(df.columns)]

# Save cleaned data
df.to_csv('cleaned_output.csv', index=False)
print("Excel cleaned and saved as cleaned_output.csv")
