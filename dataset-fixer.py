import os
import pandas as pd

# Define the directory containing the CSV files
directory = '/Volumes/Storage/Diss-Dataset/v5-output/'

# Define the target string to search for in the 'Bild' column
target_string = "com.UnityTechnologies.com.unity.template.urpblank"

# Iterate over all files in the directory
for filename in os.listdir(directory):
    if filename.endswith('.csv'):
        file_path = os.path.join(directory, filename)
        
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path)
        
        # Check if the target string is in the 'Bild' column and modify the 'Information' column
        df.loc[df['Bild'].str.contains(target_string), 'Information'] += ',car'
        
        # Save the modified DataFrame back to the CSV file
        df.to_csv(file_path, index=False)

        #sprint(f"Modified CSV file saved: {file_path}")

print("Processing complete.")