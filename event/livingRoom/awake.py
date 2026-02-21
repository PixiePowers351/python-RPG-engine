import main
main.update("move/Flat No. 102/Apartment B16/Living Room.json",[['info',"The man is now glaring at you...\nWhy did you even do that??"]])

#living room
location = 'interact/Flat No. 102/Apartment B16/Living Room'
main.changeInteraction(f'{location}/clock.json',
                       ['change the time','COLLECT clock'],

                       ["You try to reach the clock.\n... It's too high up... You need to find a ladder or a chair to reach it.\n???: What are you doing?",
                        
                        "... Why? (sigh)\nYou try to reach the clock.\n... It's too high up... We need to find a ladder or a chair to reach it.\n???: Huh? What are you doing?"],
                        
                       ['',''])