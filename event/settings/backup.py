import os
from zipfile import ZipFile
import shutil
import json

#open and load game data as json
gameData = open("gameData.json")
gameData = json.load(gameData)

#get reset file name
name = f'reset{gameData["backupCode"]}.zip'

#get absolute path of where the game is stored and stores it in python recognizable syntax of directory with /
parent =  os.getcwd().replace('\\','/')

#check if reset file already made before
if os.path.exists(name):
    #if so, move this old file into backup as a future backup file incase actual backup file is corrupted
    shutil.move(f'{parent}/{name}',f'{parent}/backup/{name}')

#completely new reset file
else:
    #create zip file in backup
    #tbh this was copy pasted for most part, dont understand what's going on but it works
    with ZipFile(f'{parent}/backup/{name}', 'w') as z:
        #adds these files
        for x in ['interact','inventory','move']:
            #check through ALL directories subdirectories and all
            for root, dirs, files in os.walk(x):
                #write files and directories to zip file
                for file in files:
                    z.write(os.path.join(root, file))
                for directory in dirs:
                    z.write(os.path.join(root, directory))
        
        #adds json file of gameData
        z.write('gameData.json') 

#creates another zip file in main directory
#same process as backup backup file but in main directory instead
with ZipFile(name, 'w') as z:
    for x in ['interact','inventory','move']:
        for root, dirs, files in os.walk(x):
            for file in files:
                z.write(os.path.join(root, file))
            for directory in dirs:
                z.write(os.path.join(root, directory))
    
    z.write('gameData.json')