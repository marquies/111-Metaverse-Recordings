import csv
import os
from tempfile import TemporaryFile
import pandas as pd
import fnmatch

def filter_log_file(file_path, filter_word, column_index):
    filtered_lines = []

    with open(file_path, 'r') as file:
        for line in file:
            columns = line.split()
            if len(columns) > column_index and columns[column_index] == filter_word:
                filtered_lines.append(line)

    return filtered_lines


gesture = "Gesture:" #"[Gesture]"
action_rt = "Right Trigger Pressed" #"[Trigger]"
action_lt = "Left Trigger Pressed" #"[Trigger]"
multiplayer = "OnNetworkSpawn"

#basepath = '/Users/breucking/Library/CloudStorage/OneDrive-Persönlich/@Fernuni/Dissertation/Experimente/MVR Prototyp/v5'
basepath = '/Volumes/Storage/Diss-Dataset/v5'

#foreach folder in basepath, get the txt, csv and mp4 files
def extract_hr(csv_file, tags):
    df = pd.read_csv(csv_file, sep=',')

    if any((0 <= value < 60) for value in df['record.heart_rate[bpm]']):
        tags.append('low_heart_rate')
    if any((60 <= value < 100) for value in df['record.heart_rate[bpm]']):
        tags.append('normal_heart_rate')
    if any((100 <= value < 200) for value in df['record.heart_rate[bpm]']):
        tags.append('high_heart_rate')
    if any((200 <= value < 300) for value in df['record.heart_rate[bpm]']):
        tags.append('very_high_heart_rate')

def extract_tags(filtered_lines):
    for line in filtered_lines:
        if gesture in line:
            columns = line.split()
            timestamp = columns[0]
            gesture_name = columns[7][:-1]
                #strip the last character from the gesture value (it's a colon)

            gesture_value = columns[8][:-1]
                #tags.append(gesture_name.lower())
                #tags.append(gesture_value.lower())
            tags.append((gesture_name + "_" + gesture_value).lower())


        if action_rt in line:
            columns = line.split()
            timestamp = columns[0]
            tags.append("right_trigger_pressed")
        if action_lt in line:
            columns = line.split()
            timestamp = columns[0]
            tags.append("left_trigger_pressed")
        if multiplayer in line:
            columns = line.split()
            timestamp = columns[0]
            #tags.append("player_joined")
            tags.append("avatar")
        

for entry in os.scandir(basepath):
    if entry.is_dir():
        log_file_path = ""
        csv_file = ""
        videofile = ""
        # in entry find the txt file
        for file in os.scandir(entry.path):
            # Wenn die Datei eine txt- oder mp4-Datei ist
            if fnmatch.fnmatch(file.name, '*.txt'):
                log_file_path = file.path
            if fnmatch.fnmatch(file.name, '*.mp4'):
                #print(file.path)
                videofile = file.path
            if fnmatch.fnmatch(file.name, '*data.csv'):
                #print(file.path)
                csv_file = file.path


        #log_file_path = basepath + entry + '/recording1/odh_logs_2024-01-24 20.17.34.569.txt'
        #csv_file = basepath + entry +  '/recording1_processed/hr_data.csv'
        #videofile = basepath + entry + "com.DefaultCompany.MyProject-20240124-211620.mp4"
        if (log_file_path != ""):
            filtered_lines = filter_log_file(log_file_path, 'Unity', 4)  # Column index is 4 because it's 0-based
        else:
            print("Directory does not contain a log file: " + entry.path)
            filtered_lines = []
        csv_items = []
        tags = []

        extract_tags(filtered_lines)

        extract_hr(csv_file, tags)


        #tags as comma separated string
        tags_string = ""
        for tag in tags:
            tags_string += tag + ","
        tags_string = tags_string[:-1]


        csv_items.append([videofile, tags_string, 0, 0, ""])

        #get folder name from entry
        f = entry.path.split (sep='/') 
        foldername = f[len(f)-1]
        
        #print csv file with csv_items
        with open('output/filtered_log-'+foldername+'.csv', 'w') as file:
            writer = csv.writer(file)
            #Bild	Information	x-Koordinate	y-Koordinate	Beschreibung
            writer.writerow(["Bild","Information","x-Koordinate","y-Koordinate","Beschreibung"])
            writer.writerows(csv_items)

        with open('output/filtered_log-'+videofile.split("/")[-1] +'.csv', 'w') as file:
            writer = csv.writer(file)
            #Bild	Information	x-Koordinate	y-Koordinate	Beschreibung
            writer.writerow(["Bild","Information","x-Koordinate","y-Koordinate","Beschreibung"])
            writer.writerows(csv_items)

        # Erstellen Sie einen DataFrame aus Ihren csv_item
        df = pd.DataFrame(csv_items, columns=["Bild","Information","x-Koordinate","y-Koordinate","Beschreibung"])
        # Speichern Sie den DataFrame als .xlsx Datei
        df.to_excel("output/filtered_log-"+foldername+".xlsx", index=False, sheet_name="Tabelle1")
  

# Usage example
#log_file_path = '/Users/breucking/Library/CloudStorage/OneDrive-Persönlich/@Fernuni/Dissertation/Experimente/MVR Prototyp/v3/odh_logs_2024-01-20 13.33.03.204.txt'

#log_file_path = basepath + '/recording1/odh_logs_2024-01-24 20.17.34.569.txt'
#csv_file = basepath + '/recording1_processed/hr_data.csv'
#videofile = "com.DefaultCompany.MyProject-20240124-211620.mp4"

#log_file_path = basepath + '/recording2/odh_logs_2024-01-24 20.29.19.907.txt'
#csv_file = basepath + '/recording2_processed/hr_data.csv'
#videofile = "com.DefaultCompany.MyProject-20240124-212656.mp4"

#log_file_path = basepath + '/recording3/odh_logs_2024-01-24 20.39.22.120.txt'
#csv_file = basepath + '/recording3_processed/hr_data.csv'
#videofile = "com.DefaultCompany.MyProject-20240124-213607.mp4"


exit()


filtered_lines = filter_log_file(log_file_path, 'Unity', 4)  # Column index is 4 because it's 0-based

#write filtered lines to file
#with open('filtered_log.txt', 'w') as file:
#    for line in filtered_lines:
#        file.write(line)



csv_items = []
tags = []

# if filetered lines contain "[Gesture]" add a new line to csv_items with the following format:
# [timestamp, "Gesture", 0,0 "GestureName", "GestureValue"]
for line in filtered_lines:
    if gesture in line:
        columns = line.split()
        timestamp = columns[0]
        gesture_name = columns[6][:-1]
        #strip the last character from the gesture value (it's a colon)

        gesture_value = columns[7][:-1]
        #tags.append(gesture_name.lower())
        #tags.append(gesture_value.lower())
        tags.append((gesture_name + "_" + gesture_value).lower())
        

    if action in line:
        columns = line.split()
        timestamp = columns[0]
        tags.append("right_trigger_pressed")
    if multiplayer in line:
        columns = line.split()
        timestamp = columns[0]
        tags.append("player_joined")

# open csv file and read into dataframe

df = pd.read_csv(csv_file, sep=',')
#print(df)
# if values in dataframe column record.heart_rate[bpm] is between 0 and 60 add low_heart_rate to tag only 1 value
# if values in dataframe column record.heart_rate[bpm] is between 60 and 100 add normal_heart_rate to tag only 1 value
# if values in dataframe column record.heart_rate[bpm] is between 100 and 200 add high_heart_rate to tag only 1 value
# if values in dataframe column record.heart_rate[bpm] is between 200 and 300 add very_high_heart_rate to tag only 1 value

if any((0 <= value < 60) for value in df['record.heart_rate[bpm]']):
    tags.append('low_heart_rate')
if any((60 <= value < 100) for value in df['record.heart_rate[bpm]']):
    tags.append('normal_heart_rate')
if any((100 <= value < 200) for value in df['record.heart_rate[bpm]']):
    tags.append('high_heart_rate')
if any((200 <= value < 300) for value in df['record.heart_rate[bpm]']):
    tags.append('very_high_heart_rate')

#tags as comma separated string
tags_string = ""
for tag in tags:
    tags_string += tag + ","
tags_string = tags_string[:-1]


csv_items.append([videofile, tags_string, 0, 0, ""])



#print csv file with csv_items
with open('output/filtered_log.csv', 'w') as file:
    writer = csv.writer(file)
    #Bild	Information	x-Koordinate	y-Koordinate	Beschreibung
    writer.writerow(["Bild","Information","x-Koordinate","y-Koordinate","Beschreibung"])
    writer.writerows(csv_items)


# write an excel file with the filtered lines

#book = xlwt.Workbook()
#sheet1 = book.add_sheet('Tabelle1')
#
## write column headers     #Bild	Information	x-Koordinate	y-Koordinate	Beschreibung
#   
#sheet1.write(0, 0, "Bild")
#sheet1.write(0, 1, "Information")
#sheet1.write(0, 2, "x-Koordinate")
#sheet1.write(0, 3, "y-Koordinate")
#sheet1.write(0, 4, "Beschreibung")
#
#
#row = 0
#for line in csv_items:
#    col = 0
#    for column in line:
#        sheewt1.write(row+1, col, column)
#        col += 1
#    row += 1
#
#name = "filtered_log.xlsx"
#book.save(name)

# Erstellen Sie einen DataFrame aus Ihren csv_item
df = pd.DataFrame(csv_items, columns=["Bild","Information","x-Koordinate","y-Koordinate","Beschreibung"])

# Speichern Sie den DataFrame als .xlsx Datei
df.to_excel("output/filtered_log.xlsx", index=False, sheet_name="Tabelle1")
  