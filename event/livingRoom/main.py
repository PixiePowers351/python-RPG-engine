import json
import os

def update(file,items):
    """updates data in json file\n\nfile = name of file & directory\n\nitems = items to be updated\n\n
    each item is added as a list [] in format [key to update, newValue].\n\n
    eg. [['info', 'heya']] in items updates info as 'heya'"""

    #open and load json file
    f = open(file,"r")
    f = json.load(f)

    #change value in dictionary of all keys listed in items
    for x in items:
        f[x[0]] = x[1]

    #write new dictionary on top of file
    with open(file, 'w', encoding='utf-8') as x:
        json.dump(f, x, ensure_ascii=False, indent=4)

def append(file,items):
    """adds new items to key with a list.\n\nfile = directory of file\n\nitems = keys and values to be appended.
    \n\n
    each item is added as a list [] in format [key to update, newValue].\n\n
    eg. [['info', 'heya']] in items appends 'heya' in list linked with info"""
    #opens file
    f = open(file,"r")
    f = json.load(f)

    #appends each item into file
    for x in items:
        f[x[0]].append(x[1])

    #rewrites file
    with open(file, 'w', encoding='utf-8') as x:
        json.dump(f, x, ensure_ascii=False, indent=4)

def move(file,newLocation):
    """moves a file to a new location\n\nfile = current file and location\n\nnewLocation = new location with file name"""
    #open file
    f = open(file,"r")
    f = json.load(f)

    #writes file to new location
    #intends it so it's not a headache to modify it later
    with open(newLocation, 'w', encoding='utf-8') as x:
        json.dump(f, x, ensure_ascii=False, indent=4)
    
    #remove file from original location
    os.remove(file)

def removeLinks(file,itemLocation,items):
    """removes links of interaction from file\n\nfile = name of file item
    \n\nitemLocation = key and value of item removed given as ['key','value'] used to find index of item
    \n\nitems = which lists to pop data\n\n
    basically this just finds index of interaction removed and removes it's data from other related lists in json file"""
    #open file
    f = open(file,"r")
    f = json.load(f)

    #remove interactions and related data
    #uses index of item in itemLocation used to pop it from other lists
    for x in items:
        f[x].pop(f[itemLocation[0]].index(itemLocation[1]))

    #rewrites item file
    with open(file, 'w', encoding='utf-8') as x:
        json.dump(f, x, ensure_ascii=False, indent=4)

def moveItem(currentLocation,itemLocation,item):
    """moves item from another item to inventory. eg. taking something from shelf to inventory
    \n\ncurrentLocation = current location of user
    \n\nitemLocation = location of item (eg. shelf)
    \n\nitem = item to be moved to inventory"""

    #moves item to inventory
    move(f'interact/{currentLocation}/{item}.json',f'inventory/{item}.json')

    #append item to inventory in json of gameData
    append('gameData.json',[['inventory',item]])

    #remove interactions of item in item it was removed
    removeLinks(f'interact/{currentLocation}/{itemLocation}.json',['interactions',f'COLLECT {item}'],["interactionsInteractStatus","interactionsTrigger","interactions"])

def changeInteraction(itemLocation, interaction, dialogue, event):
    """Changes value of an interaction dialogue &/ event
    \n\nitemLocation = location of item
    \n\ninteraction = lists of interaction
    \n\ndialogue = dialouges to be changed
    \n\nevent = events value changed to
    \n\n\n*leave dialogues / events empty if you dont want any changes"""
    #open file
    f = open(itemLocation,"r")
    f = json.load(f)

    #list of interactions index generator
    for x in range(0,len(interaction)):
        #check if interaction is present in list of interactions
        if interaction[x] in f['interactions']:
            #variable storing previous dialogue and interactions
            v = {'dialogue':f['interactionsTrigger'][f['interactions'].index(interaction[x])]['dialogue'], 'event':f['interactionsTrigger'][f['interactions'].index(interaction[x])]['event']}

            #modify dialogue / event if not blank
            if dialogue[x] != "":
                v['dialogue'] = dialogue[x]

            if event[x] != "":
                v['event'] = event[x]

            #update interactions trigger
            f['interactionsTrigger'][f['interactions'].index(interaction[x])] = v

    with open(itemLocation, 'w', encoding='utf-8') as x:
        json.dump(f, x, ensure_ascii=False, indent=4)
   