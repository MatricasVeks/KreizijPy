import json, pygame

def load_game():
    level=0
    data = None
    try:
        with open('save.json', 'r') as file:
            data = json.load(file)
        level=data["level"]
        return level
    except FileNotFoundError:
        return 0
    
def load_keybinds():
    try:
        with open("keybinds.json", "r") as f:
            keybinds = json.load(f)
    except:
        keybinds=create_keybinds()

    if len(keybinds)!=6:
        keybinds=create_keybinds()
        
    for action, key in keybinds.items():
        keybinds[action]= pygame.key.key_code(key)
    return keybinds
    

def create_keybinds():
    data={  
    "left": "a",
    "right": "d",
    "up": "w",
    "down": "s",
    "attack":"space",
    "pause":"escape"
    }
    jdata = json.dumps(data, indent=4)
    try:
        with open("keybinds.json", "w") as f:
            f.write(jdata)
    except:
        pass
    return data

def save_game(level):
    if load_game()<level:
        data = {"level" : level}
        jdata = json.dumps(data, indent=4)
        try:
            with open("save.json", "w") as f:
                f.write(jdata)
        except:
            pass