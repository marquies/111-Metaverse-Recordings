import xml.etree.ElementTree as ET

def genMMFG(filename,w,x,y,desc,cityNearBy = "", date ="", location = ""):
    #words = ["tier", "hund", "australian", "shepherd", "winter", "schnee", "braun", "weiss", "wald", "natur", "outdoor", "portrait", "huetehund"]
    words = w.split(",")
    
    # Root-Element erstellen
    root = ET.Element("de.swa.mmfg.MMFG")
    
    
    nodes = ET.SubElement(root, "nodes")
    main_node = ET.SubElement(nodes, "de.swa.mmfg.Node")
    
    
    ET.SubElement(root, "collectionElements")
    metadata = ET.SubElement(root, "generalMetadata")
    ET.SubElement(root, "timeranges")
    
    
    all_nodes = ET.SubElement(root, "allNodes")
    
    
    ET.SubElement(metadata, "longitude").text = y
    ET.SubElement(metadata, "latitude").text = x
    ET.SubElement(metadata, "aperture").text = "0"
    ET.SubElement(metadata, "exposure").text = "0"
    ET.SubElement(metadata, "focalLength").text = "0"
    ET.SubElement(metadata, "resolution").text = "0"
    ET.SubElement(metadata, "width").text = "0"
    ET.SubElement(metadata, "height").text = "0"
    ET.SubElement(metadata, "fileSize").text = "0"
    ET.SubElement(metadata, "iso").text = "0"
    if date != "":
        ET.SubElement(metadata, "date").text = date
    ET.SubElement(metadata, "shutterSpeed").text = "0"
    ET.SubElement(metadata, "lensModel").text = location
    ET.SubElement(metadata, "cityNearBy").text = cityNearBy
    ET.SubElement(metadata, "cameraModel").text = desc
    ET.SubElement(metadata, "fileName").text = filename
    
    ET.SubElement(main_node, "compositionRelationships")
    ET.SubElement(main_node, "semanticRelationships")
    ET.SubElement(main_node, "technicalAttributes")
    ET.SubElement(main_node, "assetLinks")
    
    
    node_reference = "../../nodes/de.swa.mmfg.Node"
    ET.SubElement(all_nodes, "de.swa.mmfg.Node", reference=node_reference)    
    
    ET.SubElement(main_node, "name").text = "Root-Asset"
    child_nodes = ET.SubElement(main_node, "childNodes")
    
    i = 0
    # Für jedes Wort ein Child-Node erstellen
    for word in words:
        node = ET.SubElement(child_nodes, "de.swa.mmfg.Node")
        ET.SubElement(node, "name").text = word
        ET.SubElement(node, "compositionRelationships")
        ET.SubElement(node, "semanticRelationships")
        ET.SubElement(node, "technicalAttributes")
        ET.SubElement(node, "assetLinks")
        ET.SubElement(node, "childNodes")
        node_reference = "../../nodes/de.swa.mmfg.Node/childNodes/de.swa.mmfg.Node"
        if i == 0:
            ET.SubElement(all_nodes, "de.swa.mmfg.Node", reference=node_reference)
        else:
            ET.SubElement(all_nodes, "de.swa.mmfg.Node", reference=node_reference+f"[{i+1}]")
        #ET.SubElement(all_nodes, "de.swa.mmfg.Node", reference=node_reference)
        i+=1
    
    
    # Weitere Elemente (nach Bedarf)
    weights = ET.SubElement(main_node, "weights")
    # Fügen Sie hier weitere Elemente hinzu, falls erforderlich...
    
    
    
    
    # XML-Datei schreiben
    tree = ET.ElementTree(root)
    with open(filename + ".mmfg", "wb") as file:
        tree.write(file, encoding="utf-8", xml_declaration=True)
    
    print("XML-Datei erfolgreich erstellt.")


# Liste der Wörter, die als Child-Elemente hinzugefügt werden sollen

#open an Excel file and read the words from there
import pandas as pd
#df = pd.read_excel('~/tmp/kleditz-daten.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/tmp/GMAF_Dateien/ImagesKeywords.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/tmp/Testdaten_GMAF/hitschmann.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/tmp/videos_chess/keywords_chess.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/tmp/widura/PicturesGmaf.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/Downloads/Bilder/bilder_MIR_Prochazka_1.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/Downloads/Bilder/bilder_MIR_Prochazka_1.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/Downloads/weiter Bilder/bilder_MIR_Prochazka_1.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/tmp/Datensatz_Bauvorhaben/Datensatz_Bauvorhaben.xlsx', sheet_name='Tabelle1')
#df = pd.read_excel('~/Downloads/Assets/Datensatz_Museum.xlsx', sheet_name='Tabelle1')

df = pd.read_excel('../filtered_log.xlsx', sheet_name='Tabelle1')
for index, row in df.iterrows():
    w = str(row['Information'])#.split(sep=',')
    # split row['Bild'] at /
    f = str(row['Bild']).split (sep='/')
    filename = f[len(f)-1]
    x = str(row['x-Koordinate'])
    y = str(row['y-Koordinate'])
    desc = str(row['Beschreibung'])
    if y == "nan":
        y = "0"
    if x == "nan":
        x = "0"
    if desc == "nan":
        desc = ""

    cityNearBy = ""
    date = ""
    location = ""

    # test if row has keys cityNearBy, date, location
    if 'cityNearBy' in row.keys():
        cityNearBy = row['cityNearBy']
    if 'date'in row.keys():
        date = row['date']
    if 'location'in row.keys():
        location = row['location']



    
    
    print(w)
    print(filename)
    print(x)
    print(y)
    genMMFG(filename,w,x,y,desc, cityNearBy, date, location)



#w = "tier,hund,border,collie,welpe,braun,weiss,portrait,huetehund,outdoor,wiese,gruen,ast,natur,wald"
#filename = "puppy-7427516_960_720.jpg"
#x = "17"
#y = "4"
