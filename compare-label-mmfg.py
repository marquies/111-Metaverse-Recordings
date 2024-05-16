
import pandas as pd
import xml.etree.ElementTree as ET
import os
import fnmatch

# Load the CSV file
csv_data = pd.read_csv('truth/video-annotations.csv', sep=';',  )

output_folder = "output/"

#get all unique values for csv_data first column
unique_values = csv_data['recording'].unique()


for line in unique_values:
    #remove underscores from line
    tmp_line = line.replace("_", "")
    
    for file in os.scandir(output_folder):

        # Wenn die Datei eine xlsx-Datei ist
        #print(file.name)
        if fnmatch.fnmatch(file.name, 'filtered_log-'+tmp_line+'.csv'):
            print(tmp_line + " " + file.name)
            tmp = pd.read_csv(file.path, sep=',')   
            #get first row of column Bild of the dataframe

            #print(csv_data)
            # Parse the XML file
            #tree = ET.parse('output/com.DefaultCompany.MyProject-20240124-211620.mp4.mmfg')
            filename = tmp['Bild'][0].split('/')[-1]
            
            tree = ET.parse('output/' + filename + ".mmfg")
            root = tree.getroot()

            # Extract the items from the CSV file
            #filter the csv_data for the current line
            record_annotations = csv_data[csv_data['recording'] == line]
            csv_items = record_annotations['label'].tolist()

            # Extract the items from the XML file
            xml_items = [element.text for element in root.findall('.//childNodes/de.swa.mmfg.Node/name')]

            # Check if all items in the CSV are also present in the XML
            missing_items = [item for item in csv_items if item not in xml_items]

            if missing_items:
                print('The following items are missing in the XML:', missing_items)
            else:
                print('All items in the CSV are present in the XML.')


            # calculate the true positives and false positives
            true_positives = len([item for item in csv_items if item in xml_items])
            false_positives = len([item for item in xml_items if item not in csv_items])

            # calculate the false negatives
            false_negatives = len([item for item in csv_items if item not in xml_items])

            #calculate the precision, recall and F1 score
            precision = true_positives / (true_positives + false_positives)
            recall = true_positives / (true_positives + false_negatives)
            f1_score = 2 * (precision * recall) / (precision + recall)

            print('Precision:', precision)
            print('Recall:', recall)
            print('F1 score:', f1_score)