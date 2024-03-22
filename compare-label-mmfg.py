
import pandas as pd
import xml.etree.ElementTree as ET

# Load the CSV file
csv_data = pd.read_csv('truth/video-annotations.csv', sep=';',  )

#print(csv_data)
# Parse the XML file
tree = ET.parse('output/com.DefaultCompany.MyProject-20240124-211620.mp4.mmfg')
root = tree.getroot()

# Extract the items from the CSV file
csv_items = csv_data['label'].tolist()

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