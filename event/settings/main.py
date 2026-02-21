import json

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
