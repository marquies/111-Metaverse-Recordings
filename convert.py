# Große Textvariable
text = """high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_smile
high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_smile
high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_w
high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_w
high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_wave
high_heart_rate,normal_heart_rate,left_trigger_pressed,gesture_wave
high_heart_rate,normal_heart_rate,gesture_smile
high_heart_rate,normal_heart_rate,gesture_smile
high_heart_rate,normal_heart_rate,gesture_w
high_heart_rate,normal_heart_rate,gesture_w
high_heart_rate,normal_heart_rate,gesture_wave
high_heart_rate,normal_heart_rate,gesture_wave
normal_heart_rate,left_trigger_pressed,gesture_smile
normal_heart_rate,left_trigger_pressed,gesture_smile
normal_heart_rate,left_trigger_pressed,gesture_w
normal_heart_rate,left_trigger_pressed,gesture_w
normal_heart_rate,left_trigger_pressed,gesture_wave
normal_heart_rate,left_trigger_pressed,gesture_wave
normal_heart_rate,gesture_wave
normal_heart_rate,gesture_wave
normal_heart_rate,gesture_w
normal_heart_rate,gesture_w
normal_heart_rate,gesture_smile
normal_heart_rate,gesture_smile
player_joined,normal_heart_rate,gesture_wave
player_joined,normal_heart_rate,left_trigger_pressed,gesture_w
player_joined,normal_heart_rate,FALSCH
player_joined,normal_heart_rate,gesture_smile
player_joined,normal_heart_rate,left_trigger_pressed,gesture_wave
player_joined,normal_heart_rate,gesture_w"""

count = 1
# Für jede Zeile im Text
for line in text.split('\n'):
    # Teilen Sie die Zeile an jedem Komma
    parts = line.split(',')
    # Drucken Sie die Teile
    for tag in parts:
        #if tag matches heart,
        category = "input"
        if 'heart' in tag:
            category = "biosensor"
        print(f"recording_{count},{category},{tag}")
    
    count += 1