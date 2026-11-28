import random
import json
from datetime import datetime

def get_current_confidence(old_confidence, last_tested):
    if last_tested == None:
        return old_confidence
    else:
        start = datetime.fromisoformat(last_tested)
        end = datetime.now()
        hours = (end - start).total_seconds() / 3600
        new_value = 0
        if hours < 4:
            new_value = 0
        elif hours < 12:
            new_value = 1
        elif hours < 24:
            new_value = 2
        elif hours < 144:
            new_value = 3
        elif hours < 288:
            new_value = 4
        elif hours < 1152:
            new_value = 5
        elif hours < 2304:
            new_value = 6
        else:
            new_value = 7
        old_confidence -= new_value
        if old_confidence < 0:
            return 0
        else:
            return old_confidence
def subtract_confidence(current_confidence):
    if current_confidence <= 3:
        return 0
    else:
        return current_confidence - 3
def add_confidence(current_confidence, streak):
    new_value = current_confidence + streak
    if new_value >= 10:
        return 10
    else:
        return new_value

def main():
    #ADDED COMMENT TO TEST STATE SAVED IN NEW BRANCH
    with open('content.json') as f:         #read content.json
        entries = json.load(f)              #use content from content.json to construct a dictionary containing ALL question data

    decayed = {}                            #create dict that populates with question : confidence decayed by time since last tested

    for title, data in entries.items():                             #iterate over question_title : data for each question
        decayed[title] = get_current_confidence(data[5], data[7])   #calculate and update decayed dictionary with decayed confidence

    titles = list(decayed)
    weights = [11 - decayed[t] for t in titles]  
    #key = random.choices(titles, weights=weights)[0]       ###comment this code for DEBUG
    key = 'f strings'                                  ###un-comment this line for DEBUG i.e. test a specific question instead of choosing one at random
    
    
    old_confidence = decayed[key]
    old_streak = entries[key][6]

    if entries[key][1][-4:] == '.txt':              #if entries[key][1] ends in '.txt', entries[key][1] is a filepath
        with open(entries[key][1]) as f:                #use filepath to open the txt file which contains question
            question = f.read()                         #stores content of .txt file in question variable
    else:                                           #if entries[key][1] does NOT in '.txt', entries[key][1] is the question
        question = entries[key][1]                      #stores content of .txt file in question variable             
    print(question, '\n')                               #prints question and a new line

    submission = input()                                

    if submission == entries[key][2]:                                           #if user submission matches answer, CORRECT
        print('\n' + "correct!")
        new_streak = old_streak + 1                                             #update streak
        new_confidence = add_confidence(old_confidence, new_streak)             #calculate confidence
        entries[key][5] = new_confidence                                        #update confidence
        entries[key][6] = new_streak                                            #update streak
        entries[key][7] = str(datetime.now())
        print(f'confidence increased from {old_confidence} to {new_confidence}')
        print(f'streak is now {new_streak} \n')
    else:                                                                       #if user submission does NOT match answer, WRONG
        print('\n' + "wrong! The answer is:", entries[key][2], '\n')            #inform incorrect answer given. Provide correct answer
        new_confidence = subtract_confidence(old_confidence)
        entries[key][5] = new_confidence                                        #update confidence
        entries[key][6] = 0                                                     #update streak
        entries[key][7] = str(datetime.now())
        print(f'confidence decreased from {old_confidence} to {new_confidence}')

    with open('content.json', 'w') as f:    #update content.json with new confidence and streak values
        json.dump(entries, f, indent=4)
    
if __name__ == "__main__":
    main()