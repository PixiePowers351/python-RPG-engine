import json
import os
import keyboard
from colorama import Fore, Style, Back
import time

#load location, time, date
gameData = open("gameData.json") #open gameData file
gameData = json.load(gameData) #load the file as a json / dictionary

#selection options
#dictionary with all options that the user can interact with
#main is the main home screen
#suboptions are also stored here
options = {'main':["talk","interact","move","stats"],
           "stats":['inventory','settings'],
           'settings':gameData['settings']}

#main headers for each option
dialogue = {'main':"Options",
            'talk':"Talk to:",
            'interact':"Interact with:",
            'move':"Move to:",
            'stats':f"Stats:\nName: {gameData['name']}",
            'settings':"Settings:",
            'inventory':"Inventory:"}

location = "/".join(gameData['location']) #get the current location of the user and store it as a file location with /
options['inventory'] = gameData['inventory'] #store inventory data in options

#stores current menu option
#0 -> the pointer / where the user has the cursor
#1 -> menu screen the user is on in options
pos = [0,'main']

#?basically selection pointer for item options
itemPos = 0

#load new location
def loadLocation():
    """loads data of current location and then saves data involving rooms, objects and people in options menu so that they can be interacted with"""
    data = open(f'move/{location}.json')
    data = json.load(data)
    options['talk'] = data['people']
    options['interact'] = data['items']
    options['move'] = data['roomLink']
    return data

def load(type,name):
    """loads data from a json file and returns the data\n\nTo access gameData, type = "" and name is not required\n\nsettings and inventory have exception since they are not present in the current location of user"""
    if type == 'settings' or type == 'inventory':
        data = open(f'{type}/{name}.json')
    elif type == "":
        data = open(f'gameData.json')
    else:
        data = open(f'{type}/{location}/{name}.json')
    data = json.load(data)
    return data

#data from current location is store here
roomData = loadLocation()

#variable that stores if any item has been selected
itemSelect = False

#variable that stores if an object interaction is occuring
interactionSelect = False

#stores all data involving an item / person / object so they can be interacted with as a dictionary
#basically acts like roomData but for an item
view = {}


def save(location,data):
    """save data of the json file in a particular location\n\nlocation: the file name and location\n\ndata: dictionary data to be stored in the json file"""



def update():
    global roomData
    global view
    global gameData
    global dialogue
    global location
    global options
    
    """updates gameData, certain dialogues,location data, room data, and item data in case it has been changed"""
    #loads room data, item data, and game data, and any other data that may have been changed by event
    roomData = loadLocation() #room data update

    #updates items only if item is there
    try:
        view = load(pos[1],options[pos[1]][pos[0]]) #item data update
    except:
        ""

    #gameData update // and linked options
    gameData = load("","")
    dialogue['stats'] = f"Stats:\nName: {gameData['name']}"
    location = "/".join(gameData['location'])
    options['inventory'] = gameData['inventory']


def display(t):
    """displays the menu and interactions\n\nt <- time to freeze the screen (higher t > slower response time, but more control, lower t > erratic behaviour / flickering screen)"""
    #loads these global variables since they may cause issues otherwise
    global itemSelect
    global roomData
    global view
    global gameData
    global viewInteraction

    #clear the screen
    os.system('cls')

    #location data
    if pos[1] != 'settings': #settings has no location data, thus it does not show location
        #all other menus display location
        #game data location is accessed and it is formatted to have semicolons between
        #this is followed by room location data // the little blurbs
        print(f"Location: {', '.join(gameData['location'])}\n\n{roomData['info']}\n")

    #displays the heading of current menu (settings, talk to)
    print(dialogue[pos[1]])

    #print display
    for x in range(0,len(options[pos[1]])):
        #check if the printed option is option currently pointed to
        #if so, it shows that data in a more bright way, depending on the viewMode selected by user
        if pos[0] == x:
            if pos[1] == 'talk':
                if gameData['viewMode'] == 'bold text':
                    print(f"{Fore.WHITE}{Style.BRIGHT}> ??? {Style.RESET_ALL}")
                else:
                    print(f"{Back.WHITE}{Style.BRIGHT}> ??? {Style.RESET_ALL}")
            else:
                if gameData['viewMode'] == 'bold text':
                    print(f"{Fore.WHITE}{Style.BRIGHT}> {options[pos[1]][x]} {Style.RESET_ALL}")
                else:
                    print(f"{Back.WHITE}{Style.BRIGHT}> {options[pos[1]][x]} {Style.RESET_ALL}")
        
        #check if option has been viewed / interacted with
        #checks if curently selected menu is not main or settings or stats or inventory, since this data shoudnt be dimmed upon view
        elif (pos[1] != 'main' and pos[1] != 'settings' and pos[1] != 'stats' and pos[1] and pos[1] != 'inventory') and roomData[f"{pos[1]}InteractStatus"][x] == 1:
            print(f"{Style.DIM}> {options[pos[1]][x]} {Style.RESET_ALL}")
        
        #special case for talk options, since the only way you would know someone's name is you have interacted with them
        #otherwise it shows question mark
        elif pos[1] == 'talk':
            print("> ???")

        #display options normally
        else:
            print(f"> {options[pos[1]][x]}")

    #check no of items in a menu; if no items, return empty dialogue function
    if len(options[pos[1]]) == 0:
        print(gameData[f'empty{pos[1]}'])

    #print extra options if an item has been selected
    if itemSelect:
        #print little blurbs of the object
        print(f"\n{view['dialogue']}")

        #print possible interactions with object / person
        for x in range(len(view['interactions'])):
            #check if currently printed interaction is the one being pointed to and displays it in a brighter way if so depending on viewMode
            if x == itemPos:
                if gameData['viewMode'] == 'bold text':
                    print(f"{Fore.WHITE}{Style.BRIGHT}> {view['interactions'][x]} {Style.RESET_ALL}")
                else:
                    print(f"{Back.WHITE}{Style.BRIGHT}> {view['interactions'][x]} {Style.RESET_ALL}")
            
            #check if it is not inventory or settings and checks if the interaction has been done
            elif pos[1] != "settings" and view['interactionsInteractStatus'][x] == 1:
                #displays the option dimmed
                print(f"{Style.DIM}> {view['interactions'][x]} {Style.RESET_ALL}")    

            #print option normally
            else:
                print(f"> {view['interactions'][x]}")

        #if user selects an interaction
        if interactionSelect:
            viewInteraction = view['interactions'][itemPos] #interaction
            #checks if interactionTrigger of interactions's dialouge option is empty
            if view['interactionsTrigger'][itemPos]['dialogue']:
                #if not empty, it prints the dialogue
                print()
                print(view['interactionsTrigger'][itemPos]['dialogue'])

            #if any event file is linked in interactionsTrigger of interaction
            if view['interactionsTrigger'][itemPos]['event']:
                #runs the file
                os.system(f"python event/{view['interactionsTrigger'][itemPos]['event']}")
                update() #update all necessary variables

            #interaction that occured is stored to be marked as viewed

    #pauses program for few seconds to ensure controllability and prevent flickering
    time.sleep(t)

#backup data (debug mode)
#this variable if enabled creates backup at start and reverts back to old file when done
#prevents changes occuring when interacting
debugBackup = False
#enters debug mode if d is pressed

#timer to give 1second input
print("Press ctrl to enter debug mode")
timer = time.time()
while time.time() - timer < 1: #checks if ctrl is pressed within 1second
    if keyboard.is_pressed('ctrl'):
        debugBackup = True
        print('Entered debug backup: any changes are reverted when you press x on main menu')
        time.sleep(0.75) #pauses for some time

#create backup file
if debugBackup:
    #get code
    code = input('Enter backup code: ') #enter backup code
    gameData['backupCode'] = code #code stired in gameData
    save("gameData.json",gameData) #change backup code on gameData
    os.system(f"python event/settings/backup.py") #run file that creates backup

#initial displaying of menu
display(0)

#main program interaction loop
while True:
    #navigate menu
    #keys allow to move up/down, incrementing pos[0] (pointer) and updating display to respond
    if keyboard.is_pressed('up') and pos[0] > 0:
        pos[0] -= 1
        display(0.1)
    
    if keyboard.is_pressed('down') and pos[0] < len(options[pos[1]])-1:
        pos[0] += 1
        display(0.1)
    
    #select option
    if keyboard.is_pressed('enter'):
        #check if interaction not in main options interaction variable (the one with settings and stuff // means it is going to load an item)
        if options[pos[1]][pos[0]] not in options.keys():
            #open data of file (pos[1] is location of item (type // person))
            #options[pos[1]][pos[0]] is item name without json tag
            view = load(pos[1],options[pos[1]][pos[0]]) 

            #mark that an item has been selected
            itemSelect = True
            
            #update display
            display(0.2)

            #move pointer for item selection as 0 (beginning of list)
            itemPos = 0
            
            #if there are any items to interact with
            #if not, it will only show dialouge options
            while True:
                #these three run only if any interactions are available
                #move cursor
                if len(view['interactions'])>0 and keyboard.is_pressed('up') and itemPos > 0:
                    itemPos -= 1
                    display(0.1)
                if len(view['interactions'])>0 and keyboard.is_pressed('down') and itemPos < len(view['interactions'])-1:
                    itemPos += 1
                    display(0.1)

                #select option
                if len(view['interactions'])>0 and keyboard.is_pressed('enter'):
                    interactionSelect = True #mark that an interaction is occuring
                    display(0.2) #update display

                    #this is just a bugfix because the settings menu would "freeze" because nothing was done
                    #so this is like an additional display update
                    #the setting doesnt need to run more than once and interaction is over, so interactionSelect is flagged as false
                    if pos[1] == 'settings':
                        interactionSelect = False
                        display(0)

                    #all other cases where this doesnt matter
                    else:
                        #second loop
                        while True:
                            #go back the oage when user presses x or enter // some users may not know x goes back
                            if keyboard.is_pressed('x') or keyboard.is_pressed('enter'):
                                interactionSelect = False #mark that interaction is stopped

                                #update view status
                                #checks if interaction there after interaction for one-time interactions
                                if viewInteraction in view['interactions'] and view['interactionsInteractStatus'][view['interactions'].index(viewInteraction)] == 0:
                                    view['interactionsInteractStatus'][view['interactions'].index(viewInteraction)] = 1 

                                    #update item view interaction
                                    #special case for inventory since inventory items are in seperate tab
                                    if pos[1] == 'inventory':
                                        save(f'inventory/{options[pos[1]][pos[0]]}.json',view)

                                    else:
                                        #update files
                                        save(f'{pos[1]}/{location}/{options[pos[1]][pos[0]]}.json',view)
                                
                                #update display and end process
                                display(0.1)
                                break

                #go back to options
                if keyboard.is_pressed('x'):
                    itemSelect = False #item select marked false

                    #change interact status
                    #settings/inventory doesnt need to be greyed out
                    if pos[1] != 'settings' and pos[1] != 'inventory':
                        #check if all items have been interacted with and data of interaction is still 0
                        if view['interactionsInteractStatus'].count(1) == len(view['interactionsInteractStatus']) and roomData[f"{pos[1]}InteractStatus"][pos[0]] == 0:
                            roomData[f"{pos[1]}InteractStatus"][pos[0]] = 1 #update view status for main item
                            save(f'move/{location}.json',roomData) #update file
                    
                    #end loop
                    break

        #not an item (like a menu or something)    
        else:
            pos[1] = options[pos[1]][pos[0]] #change directory to one selected
            pos[0] = 0 #move pointer back to the top

        #update display
        display(0.1)

    #cancel
    if keyboard.is_pressed('x'):
        pos[1] = 'main' #go back to main directory
        pos[0] = 0 #bring pointer back to top
        display(0.1) #update display


    #debug mode revert: reverts back to original if debug mode was pressed
    if debugBackup and keyboard.is_pressed('ctrl'):
        os.system(f"python event/settings/reset.py")
        update()
        display(0.1)
