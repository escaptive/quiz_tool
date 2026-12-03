import json
from itertools import islice

with open("/home/escaptive/workspace/quiz_tool/questions_data/CompTIA_A+_220-1201-Learn_Tech_From_Zero/test.json") as f:         
    entries = json.load(f)                                    

#for key, data in entries.items():                             
#    print(key, data["confidence"]) 


third_dict = next(islice(entries.values(), 2, None), None)  
print(third_dict)            