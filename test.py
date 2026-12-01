import random

with open(chosen_filepath) as f:         #read content.json
    entries = json.load(f)              #use content from content.json to construct a dictionary containing ALL question data

decayed = {}                            #create dict. populates -> question_title : confidence decayed by time since last tested
timestamp = {}                        #create dict. populates -> question_titke : last tested 

for title, data in entries.items():                             #iterate over question_title : data for each question
    decayed[title] = get_current_confidence(data[5], data[7])   #calculate and update decayed dictionary with decayed confidence
    timestamp[title] = get_duration(data[7])                  #calculate no. of hours_since_last_testd question is last tested, update timestamp 
