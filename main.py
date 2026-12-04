import random, json, sys
from datetime import datetime
from pathlib import Path
from difflib import SequenceMatcher

def get_duration(timestamp):
    start = datetime.fromisoformat(timestamp)
    end = datetime.now()
    duration = (end - start).total_seconds() / 3600
    return round(duration, 4)
def get_current_confidence(old_confidence, timestamp):
    if timestamp == None:
        return old_confidence
    else:
        hours_since_last_testd = get_duration(timestamp)
        new_value = 0
        if hours_since_last_testd < 4:
            new_value = 0
        elif hours_since_last_testd < 12:
            new_value = 1
        elif hours_since_last_testd < 24:
            new_value = 2
        elif hours_since_last_testd < 144:
            new_value = 3
        elif hours_since_last_testd < 288:
            new_value = 4
        elif hours_since_last_testd < 1152:
            new_value = 5
        elif hours_since_last_testd < 2304:
            new_value = 6
        else:
            new_value = 7
        return max(old_confidence - new_value, 0)
def subtract_confidence(current_confidence):
    return max(current_confidence - 3, 0)
def add_confidence(current_confidence, streak):
    return min(current_confidence + streak, 10)
def simplify(string):
    old_chars = list(string)
    new_chars = []

    for char in old_chars:
        if char.isalnum():
            new_chars.append(char.lower())

    return "".join(new_chars)
def answer_check(answer, submission):
    similarity = SequenceMatcher(None, simplify(answer), simplify(submission)).ratio()
    if similarity == 1:
        return 'correct'
    elif similarity > 0.8:
        return 'similar'
    else:
        return 'incorrect'
def print_report(session_stats):
    rate = int(round((session_stats['correct']/session_stats['questions completed'])*100, 0))
    print(
        '\nthanks for using quiz tool!\n',
        f'{session_stats['questions completed']} questions completed\n',
        f'{session_stats['correct']} right\n',
        f'{session_stats['incorrect']} wrong\n',
        f'{rate}% rate\n'
    )
def exit_program(session_stats):
    if session_stats['questions completed'] > 0:
        print_report(session_stats)
        print("goodbye!")
    else:
        print("goodbye!")
    sys.exit()

def main():

    session_stats = {
        'questions completed': 0,
        'correct': 0,
        'incorrect': 0,
    }
    
    directory_questions_data = Path(__file__).resolve().parent / "questions_data"

    paths_and_file_titles = {}
    topics = []
    for i, file_path in enumerate(sorted(directory_questions_data.iterdir())):
        paths_and_file_titles[str(i+1)] = [file_path, file_path.name]
        topics.append(str(i+1))

    while True:

        print('please select topic/test bank', '\n')
        for file in paths_and_file_titles.items():
            print(f'{file[0]}. {file[1][1]}')

        while True:
            topic_selection = input()
            if topic_selection.lower() == 'exit':
                exit_program(session_stats)
            elif topic_selection in topics:
                chosen_filepath = paths_and_file_titles[topic_selection][0]
                print(f'you have selected {paths_and_file_titles[topic_selection][1]}', '\n')
                break
            else:
                print("incorrect user input.")

        topic_selected = True
        while topic_selected:

            print(
                'please select test mode: [TYPE 1, 2 OR 3]', '\n',
                '1. standard', '\n',
                '2. prioritize least confident', '\n',
                '3. prioritize time since last tested', '\n'
                )

            while True: 
                mode_selection = input()
                if mode_selection.lower() == 'exit':
                    exit_program(session_stats)
                if mode_selection.lower() == 'change topic':
                    proceed = False
                    break
                elif mode_selection not in ('1', '2', '3'):
                    print('incorrect user input. please select 1, 2 or 3')
                else:
                    proceed = True
                    break
            
            if proceed != True:
                break

            mode_selected = True
            while mode_selected:

                with open(chosen_filepath) as f:         
                    entries = json.load(f)              

                decayed = {}                            
                timestamp = {}                         

                for question_index, data in entries.items():                             
                    decayed[question_index] = get_current_confidence(data["confidence"], data["time last tested"])   
                    timestamp[question_index] = get_duration(data["time last tested"])                   

                if mode_selection == '1':                                                                           
                    titles = list(decayed)                                                                  
                    weights = [11 - decayed[t] for t in titles]                                             
                    key = random.choices(titles, weights=weights)[0]                                                                                                               
                elif mode_selection == '2':                                                                 
                    titles = dict(sorted(decayed.items(), key=lambda item: item[1]))                        
                    key = list(titles)[0]                                                                   
                elif mode_selection == '3':                                                                         
                    titles = dict(sorted(timestamp.items(), key=lambda item: item[1], reverse=True))      
                    key = list(titles)[0]                                                                   


                # debug tool: - verify that the above code block orders questions by 
                #               confidence or by time since last tested
                #             - print to verify that chosen question is the one with
                #               either thelowest confidence or longst time since
                #               last tested 
                #------------------------------------------------------------------
                #for x, value in titles.items():
                #    print(x, value)
                #print("\n", "TEST", 'CHOSEN KEY', key, "\n")
                #------------------------------------------------------------------

                old_confidence = decayed[key]
                old_streak = entries[key]["streak"]
                
                question = entries[key]["question"]                                  
                print(question, '\n')                               

                while True:

                    submission = input()                                                                              #user submits their answer                                
                    if submission.lower() == 'exit':
                        exit_program(session_stats)
                    elif submission.lower() == 'change mode':
                        mode_selected = False
                        break
                    elif submission.lower() == 'change topic':
                        mode_selected = False
                        topic_selected = False
                        break

                    check = answer_check(submission, entries[key]["answer"])
                    if check == "correct":                                           #if user submission matches answer, CORRECT
                        print('\n' + "correct!")
                        new_streak = old_streak + 1                                                 #update streak
                        new_confidence = add_confidence(old_confidence, new_streak)                 #calculate confidence
                        entries[key]["confidence"] = new_confidence                                            #update confidence
                        entries[key]["streak"] = new_streak                                                #update streak
                        entries[key]["time last tested"] = str(datetime.now())                                       #update time at which question was last tested i.e. now
                        session_stats['questions completed'] += 1
                        session_stats['correct'] += 1
                        print(f'confidence increased from {old_confidence} to {new_confidence}')
                        print(f'streak is now {new_streak} \n')
                        break
                    elif check == "similar":
                        print("\nplease re-submit answer\n",
                                "- check for spelling errors\n",
                                "- check for correct usage of plural/singular words\n"
                                )
                    elif check == "incorrect":                                                                      #if user submission does NOT match answer, WRONG
                        print('\n' + "wrong! The answer is:", entries[key]['answer'], '\n')                #inform incorrect answer given. Provide correct answer
                        new_confidence = subtract_confidence(old_confidence)
                        entries[key]["confidence"] = new_confidence                                            #update confidence
                        entries[key]["streak"] = 0                                                         #update streak
                        entries[key]["time last tested"] = str(datetime.now())                                       #update time at which question was last tested i.e. now
                        session_stats['questions completed'] += 1
                        session_stats['incorrect'] += 1
                        print(f'confidence decreased from {old_confidence} to {new_confidence}')
                        break

                with open(chosen_filepath, 'w') as f:        #open content.json with write permission
                    json.dump(entries, f, indent=4)         #update content.json with new confidence, streak and timestamp values

if __name__ == "__main__":
    main()