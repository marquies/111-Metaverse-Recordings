import xml.etree.ElementTree as ET

def genMMFG(filename,w,x,y):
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
    ET.SubElement(metadata, "shutterSpeed").text = "0"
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
        if i > 1:
            node_reference += f"[{i}]"
        ET.SubElement(all_nodes, "de.swa.mmfg.Node", reference=node_reference)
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
df = pd.read_excel('~/tmp/GMAF_Bilder_JuliaBattke_FaPra2023_MMIR.xlsx', sheet_name='Tabelle1')
for index, row in df.iterrows():
    w = row['Information']#.split(sep=',')
    filename = row['Bild'].split(sep='/')[9]
    x = str(row['x-Koordinate'])
    y = str(row['y-Koordinate'])

    print(w)
    print(filename)
    print(x)
    print(y)
    genMMFG(filename,w,x,y)



#w = "tier,hund,border,collie,welpe,braun,weiss,portrait,huetehund,outdoor,wiese,gruen,ast,natur,wald"
#filename = "puppy-7427516_960_720.jpg"
#x = "17"
#y = "4"
