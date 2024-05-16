import os
import csv
import pandas as pd
import subprocess
import os
import sys
import time
import concurrent.futures


def calculate_for_item(item, k, trs):
    print(f"Calculating for {item}")
    return calculateSingle(ground_truth, directory_path, item, jar_file, type, k, trs)


def execute_java(java_file, type, query):

    # Check if the file exists
    if not os.path.exists(java_file):
        print(f"Java file {java_file} not found.")
        return
    
    #set the working directory
    os.chdir(os.path.dirname(java_file))

    commands = ['java']
    args = "--add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.io=ALL-UNNAMED --add-opens java.management/javax.management.openmbean=ALL-UNNAMED --add-opens java.base/java.lang.reflect=ALL-UNNAMED --add-opens java.base/java.util=ALL-UNNAMED --add-opens java.base/java.text=ALL-UNNAMED --add-opens java.base/java.net=ALL-UNNAMED --add-opens java.desktop/java.awt.font=ALL-UNNAMED --illegal-access=warn -Xmx16000m -Djava.library.path=/home/breucking/dev/opencv_build/opencv/build/lib/"
    commands.extend(args.split(" "))
    # add multiple items to the list commands

        
    commands.extend(['-jar', java_file])
    commands.extend(["-q", "-type", type, "-input", query])
    
    print(commands)
    # Execute the Java program
    process = subprocess.Popen(commands, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()

    # Print the output
    #if output:
    #    print(output.decode('utf-8'))


    # Print the error
    #if error:
    #    print(error.decode('utf-8'))

    return output.decode('utf-8')

def compareTags(a,b):
    # Konvertieren Sie die Strings in Listen
    a_tags = a.split(',')
    b_tags = b.split(',')


    # Entfernen Sie führende und nachfolgende Leerzeichen von den Elementen
    a_tags = [info.strip() for info in a_tags]
    b_tags = [info.strip() for info in b_tags]

    #remove trailing slashes from the tags
    a_tags = [info.rstrip('/') for info in a_tags]
    b_tags = [info.rstrip('/') for info in b_tags]

    # Entfernen von leeren Strings ''
    a_tags = list(filter(None, a_tags))
    b_tags = list(filter(None, b_tags))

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

def find_information_in_csv(ground_truth, directory, video_name):
    match_results = []
    # Store the matching rows from the first file search
    matching_info = None
    
    #matching_info = find_matching_info(directory, video_name)
    matching_info = find_information_in_excel(ground_truth + "Experiment-Auswirkungen-LargeSample.xlsx", video_name)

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
                    if compareTags(matching_info, row['Information']) >=trs*100:
                        #print(f"Found matching Information in file: {filename}")
                        out = filename.split('-')[1].split('.')[0]
                        print(out)
                        match = row['Bild'].split('/')[-1]
                        match_results.append(match)
                        break  # Assuming you only want to report each file once per match
    return match_results

def calculate_precision_at_k(retrieved_elements, gt_entries, k):
     x = [None] * (k)
     # remove trailing slashes from the retrieved elements
     retrieved_elements = [info.rstrip('/') for info in retrieved_elements]
     # remove trailing slashes from the ground truth entries
     gt_entries = [info.rstrip('/') for info in gt_entries]
     
     for i in range(0,k):
         re_at_k = set(retrieved_elements[0:i+1])
         #print(f"Retrieved at {i}: {re_at_k}")
         #print(f"Ground Truth: {gt_entries}")
         #print(f"Intersection: {re_at_k & set(gt_entries)}")
         precision_at_k = len(re_at_k & set(gt_entries)) / len(re_at_k)
         relevance_at_k = 0;
         if retrieved_elements[i] in gt_entries:
             relevance_at_k = 1;
         
         #print(f"Precision at {i}: {precision_at_k} x Relevance at {i}: {relevance_at_k}")
         x[i] = precision_at_k * relevance_at_k
         
     print(x)
     print(f"len(gt_entries): {len(gt_entries)}")
     ap = 1 / len(gt_entries) * sum(x)
     return ap

def calculateSingle(ground_truth, directory_path, video_name, jar_file, type, k, trs):
    gt_entries = find_information_in_csv(ground_truth, directory_path, video_name)

    # execute java programm and capture output

    output = execute_java(jar_file, type, video_name)

    print(f"Entries: {gt_entries}")

    count_results = 0
    count_tp = 0
    count_fp = 0
    #strip all lines from outut until the second "Difference..." line
    difference_count = 0
    retrieved_elements = []
    for line in output.split('\n'):
        if "Difference" in line:
            difference_count += 1
            continue
        if difference_count != 2:
            continue
        if line == "":
            continue    

        result = line.strip().split(',')
        file = result[0]
        retrieved_elements.append(file)
        if (float(result[1]) < trs):
            continue
        
        file = file.split('/')[0]
        if file in gt_entries:
            print(f"Found matching entry: {result[0]} with similarity: {result[1]}")
            count_tp += 1
        else:
            print(f"Entry {result[0]} not found in the list of matching entries")
            count_fp += 1
        

        #print(line)

    count_fn = len(gt_entries) - count_tp
    print(f"True Positives: {count_tp}")
    print(f"False Positives: {count_fp}")
    print(f"Precision: {count_tp / (count_tp + count_fp)}")
    print(f"Recall: {count_tp / (count_tp + count_fn)}")
    print(f"F1-Score: {(2 * count_tp) / (2 * count_tp + count_fp + count_fn)}")

 

    # Example usage:
    ap = calculate_precision_at_k(retrieved_elements, gt_entries, k)
    print(f"Average Precision: {ap}")

    return ap




# Example usage:
ground_truth = "/mnt/storage/Diss-Dataset/v5/"
directory_path = '/mnt/storage/Diss-Dataset/v5-output/'  # Replace with the path to your CSV files
video_name = 'com.UnityTechnologies.com.unity.template.urpblank-20240503-165901.mp4'  # Replace with the actual video file name you're looking for
jar_file = './gmaf-mv-1.0-SNAPSHOT-jar-with-dependencies.jar'  # Replace with the path to your Java file
trs = 0.8
k = 10
type = "similarity"


r_ap = []

xls = pd.ExcelFile(ground_truth + "Experiment-Auswirkungen-LargeSample.xlsx")

# Lesen Sie die Daten aus den beiden Blättern
df1 = pd.read_excel(xls, "Mapping")


#for item in df1['Record']:
#    print(f"Calculating for {item}")
#    r_ap.append(calculateSingle(ground_truth, directory_path, video_name, jar_file, type, trs))
    
ks = [5,10,20,50,111]
maps = [None, None, None, None, None]


for i in range(0,len(ks)):
    # Erstellen Sie einen ThreadPoolExecutor
    current_k = ks[i]
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        # Verwenden Sie map, um die Funktion calculate_for_item auf alle Elemente in df1['Record'] anzuwenden
        r_ap = list(executor.map(calculate_for_item, df1['Record'],[current_k]*len(df1['Record']), [trs]*len(df1['Record'])))
    m_ap = 1/len(r_ap) * sum(r_ap)
    maps[i] = m_ap
    print(f"Mean Average Precision: {m_ap}")

print(ks)
print(maps)

