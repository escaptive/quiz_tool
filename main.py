import random, json, sys
from datetime import datetime
from pathlib import Path

def get_duration(hours_since_last_test):
    start = datetime.fromisoformat(hours_since_last_test)
    end = datetime.now()
    hours = (end - start).total_seconds() / 3600
    return round(hours, 4)
def get_current_confidence(old_confidence, hours_since_last_test):
    if hours_since_last_test == None:
        return old_confidence
    else:
        hours = get_duration(hours_since_last_test)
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
def exit_program_1():
    print('goodbye drongo')
    sys.exit()

def main():
    
    directory_questions_data = Path(__file__).resolve().parent / "questions_data"

    paths_and_file_titles = {}
    topics = []
    for i, file_path in enumerate(sorted(directory_questions_data.iterdir())):
        paths_and_file_titles[str(i+1)] = [file_path, file_path.name]
        topics.append(str(i+1))

    print('please select topic/test bank', '\n')
    for file in paths_and_file_titles.items():
        print(f'{file[0]}. {file[1][1]}')
    
    topic_selection = None
    error_msg_1 = "incorrect user input."
    while topic_selection not in topics:
        try:
            topic_selection = input()
            if topic_selection == 'exit' or topic_selection == 'EXIT':
                exit_program_1()
            elif topic_selection in topics:
                chosen_filepath = paths_and_file_titles[topic_selection][0]
                print(f'you have selected {paths_and_file_titles[topic_selection][1]}', '\n')
            else:
                print(error_msg_1)
        except Exception:
            print(error_msg_1)
    
    while True:

        print(
            'please select test mode: [TYPE 1, 2 OR 3]', '\n',
            '1. standard', '\n',
            '2. prioritize least confident', '\n',
            '3. prioritize time since last tested', '\n'
            )

        mode_selection = None                                                     #USER MODE SELECT
        valid_modes = ['1', '2', '3', 'exit', 'EXIT']
        error_msg_2 = 'incorrect user input. please select 1, 2 or 3'
        while mode_selection not in valid_modes:                                  
            try:                                                        
                mode_selection = input()                                          #user select mode_selection(convert input to int)
                if mode_selection == 'exit' or mode_selection == 'EXIT':
                    exit_program_1()
                elif mode_selection not in valid_modes:                           #check if user input is correct
                        print(error_msg_2)                                #return error
            except Exception:                                           #if user does not submitt a number, cannot be converted to int
                print(error_msg_2)                                        #return error

        while True:

            with open(chosen_filepath) as f:         #read content.json
                entries = json.load(f)              #use content from content.json to construct a dictionary containing ALL question data

            decayed = {}                            #create dict. populates -> question_title : confidence decayed by time since last tested
            hours_since_last_test = {}                        #create dict. populates -> question_titke : last tested 

            for title, data in entries.items():                             #iterate over question_title : data for each question
                decayed[title] = get_current_confidence(data[5], data[7])   #calculate and update decayed dictionary with decayed confidence
                hours_since_last_test[title] = get_duration(data[7])                  #calculate no. of hours question is last tested, update hours_since_last_test 

            if mode_selection == '1':                                                                           #MODE 1: TEST AT RANDOM, WITH A BIAS TOWARD LOW CONFIDENCE QUESTIONS
                titles = list(decayed)                                                                  #creates list of question_titles
                weights = [11 - decayed[t] for t in titles]                                             #creates list of weights for teach question_title
                key = random.choices(titles, weights=weights)[0]                                        #chooses question_title at random, biased toward lower confidence questions                                                                       
            elif mode_selection == '2':                                                                         #MODE 2: TEST LEAST CONFIDENT QUESTIONS FIRST
                titles = dict(sorted(decayed.items(), key=lambda item: item[1]))                        #sorts decayed by confidence from lowest to highest
                key = list(titles)[0]                                                                   #retrives first question_title i.e. question_title with lowest confidence
            elif mode_selection == '3':                                                                         #MODE 3: TEST QUESTIONS BASED ON WHEN THEY WERE LAST TESTED
                titles = dict(sorted(hours_since_last_test.items(), key=lambda item: item[1], reverse=True))      #sorts last_decayed by no. of hours since last tested from high to low
                key = list(titles)[0]                                                                   #retrives first question_title i.e. question_title that was tested least recently

            #key = 'f strings'                                       ###un-comment this line for DEBUG i.e. test a specific question instead of choosing one at random

            old_confidence = decayed[key]
            old_streak = entries[key][6]

            if entries[key][1][-4:] == '.txt':              #if entries[key][1] ends in '.txt', entries[key][1] is a filepath
                with open(entries[key][1]) as f:                #use filepath to open the txt file which contains question
                    question = f.read()                         #stores content of .txt file in question variable
            else:                                           #if entries[key][1] does NOT in '.txt', entries[key][1] is the question
                question = entries[key][1]                      #stores content of .txt file in question variable             
            print(question, '\n')                               #prints question and a new line

            submission = input()                                                            #user submits their answer                                
            if submission == 'exit' or submission == 'EXIT':
                exit_program_1()
            else:
                if submission == entries[key][2]:                                           #if user submission matches answer, CORRECT
                    print('\n' + "correct!")
                    new_streak = old_streak + 1                                                 #update streak
                    new_confidence = add_confidence(old_confidence, new_streak)                 #calculate confidence
                    entries[key][5] = new_confidence                                            #update confidence
                    entries[key][6] = new_streak                                                #update streak
                    entries[key][7] = str(datetime.now())                                       #update time at which question was last tested i.e. now
                    print(f'confidence increased from {old_confidence} to {new_confidence}')
                    print(f'streak is now {new_streak} \n')
                else:                                                                       #if user submission does NOT match answer, WRONG
                    print('\n' + "wrong! The answer is:", entries[key][2], '\n')                #inform incorrect answer given. Provide correct answer
                    new_confidence = subtract_confidence(old_confidence)
                    entries[key][5] = new_confidence                                            #update confidence
                    entries[key][6] = 0                                                         #update streak
                    entries[key][7] = str(datetime.now())                                       #update time at which question was last tested i.e. now
                    print(f'confidence decreased from {old_confidence} to {new_confidence}')

                with open(chosen_filepath, 'w') as f:        #open content.json with write permission
                    json.dump(entries, f, indent=4)         #update content.json with new confidence, streak and timestamp values
    
if __name__ == "__main__":
    main()