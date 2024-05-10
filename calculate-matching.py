import os
import csv
import pandas as pd

def compareTags(a,b):
    # Konvertieren Sie die Strings in Listen
    a_tags = a.split(',')
    b_tags = b.split(',')


    # Entfernen Sie führende und nachfolgende Leerzeichen von den Elementen
    a_tags = [info.strip() for info in a_tags]
    b_tags = [info.strip() for info in b_tags]
    # add a tag "root-asset" to the lists
    a_tags.append("root-asset")
    b_tags.append("root-asset")

    a_tags_set = set(a_tags)
    b_tags_set = set(b_tags)

    #print(a_tags_set)
    #print(b_tags_set)

    #intersection = a_tags_set & b_tags_set
    #union = a_tags_set | b_tags_set
    
    #matching_percentage = (len(union) / len(intersection)) * 100
    intersection = a_tags_set & b_tags_set
    #print (f"Calc = {len(intersection)} / {len(a_tags_set)} * 100")
    matching_percentage = (len(intersection) / len(a_tags_set)) * 100
    return matching_percentage

def find_matching_info(directory, video_name):
    # Loop through each file in the directory
    for filename in os.listdir(directory):
        if filename.startswith('filtered_log-recording') and filename.endswith('.csv'):
            with open(os.path.join(directory, filename), mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    file_name = os.path.basename(row['Bild'])
                    if file_name == video_name:
                        matching_info = row['Information']
                        return matching_info  # Return the matching information
    return None  # Return None if no matching information is found

def find_information_in_excel(file_path, video_name):
    # Lesen Sie die Excel-Datei
    xls = pd.ExcelFile(file_path)

    # Lesen Sie die Daten aus den beiden Blättern
    df1 = pd.read_excel(xls, "Mapping")
    df2 = pd.read_excel(xls, "recording_index")

    # Suchen Sie in Spalte B von Blatt 1 nach dem Datensatz video_name
    record = df1[df1['Record'] == video_name]["Movie"]

    #print(f"Record: {record.values[0]}")
    

    # Suchen Sie in Spalte L von Blatt 2 nach dem Wert
    matching_row = df2[df2['Name'] == record.values[0]]["label"]
    print(f"Matching Row: {matching_row.values[0]}")
    return matching_row.values[0]

def find_information_in_csv(directory, video_name):
    match_results = []
    # Store the matching rows from the first file search
    matching_info = None
    
    #matching_info = find_matching_info(directory, video_name)
    matching_info = find_information_in_excel("/Users/breucking/Library/CloudStorage/OneDrive-Persönlich/@Fernuni/Dissertation/Experimente/MVR Prototyp/v5/Experiment-Auswirkungen-LargeSample.xlsx", video_name)

    # If no information is found for the given video name, exit the function
    if not matching_info:
        print("No matching information found for the given video name.")
        return


    # If no information is found for the given video name, exit the function
    if not matching_info:
        print("No matching information found for the given video name.")
        return

    # Search other CSV files for the same 'Information'
    print("Matching Information found. Searching other files for this Information...")
    print(f"Searching for Information: {matching_info}")
    for filename in os.listdir(directory):
        if filename.startswith('filtered_log-recording') and filename.endswith('.csv'):
            with open(os.path.join(directory, filename), mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    #print(f"Checking file: {matching_info} ")
                    #print(f"Checking file: {filename} for matching Information with row: {row['Information']} result: ")#{compareTags(row['Information'], matching_info)}")
                    if compareTags(matching_info, row['Information']) >=80:
                        #print(f"Found matching Information in file: {filename}")
                        out = filename.split('-')[1].split('.')[0]
                        print(out)
                        match_results.append(out)
                        break  # Assuming you only want to report each file once per match
        return match_results

# Example usage:
directory_path = './output'  # Replace with the path to your CSV files
video_name = 'com.UnityTechnologies.com.unity.template.urpblank-20240503-165901.mp4'  # Replace with the actual video file name you're looking for
find_information_in_csv(directory_path, video_name)
