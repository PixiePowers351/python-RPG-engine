import shutil
from zipfile import ZipFile
import os
import json

gameData = open("gameData.json")
gameData = json.load(gameData)
code = gameData['backupCode']

#remove all directories with object info
for x in ['interact','inventory','move']:
    if len(os.listdir(x)) != 0:
        shutil.rmtree(x)

#remove main data file
os.remove('gameData.json')

#reload data from backup created
with ZipFile(f'backup/reset{code}.zip', 'r') as zip_ref:
    zip_ref.extractall('')

#if inventory not there since backup had no inventory data
if not os.path.exists('inventory'):
    os.makedirs('inventory')