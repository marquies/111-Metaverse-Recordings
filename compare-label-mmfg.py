
import pandas as pd
import xml.etree.ElementTree as ET

# Load the CSV file
csv_data = pd.read_csv('truth/video-annotations.csv', sep=';' )

# Parse the XML file
tree = ET.parse('output/com.DefaultCompany.MyProject-20240124-211620.mp4.mmfg')
root = tree.getroot()

# Extract the items from the CSV file
csv_items = csv_data['label'].tolist()

# Extract the items from the XML file
xml_items = [element.text for element in root.findall('.//de.swa.mmfg.Node/name')]

# Check if all items in the CSV are also present in the XML
missing_items = [item for item in csv_items if item not in xml_items]

if missing_items:
    print('The following items are missing in the XML:', missing_items)
else:
    print('All items in the CSV are present in the XML.')