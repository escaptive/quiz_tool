# formatting content.json
    - questions are stored in content.json using the following format -> dict[list[str | int | None]]
    - dict key = question title
    - dict value = list [topic, question, answer, explanation, notes, confidence value, streak].
       {
           question title: [
               [0] topic,
               [1] question OR filepath to <question.txt>,
               [2] answer,
               [3] explanation,
               [4] notes,
               [5] confidence value
               [6] streak,
               [7] timestamp
           ],
           question title: [
               [0] topic,
               [1] question,
               [2] answer,
               [3] explanation,
               [4] notes
               [5] confidence value
               [6] streak
               [7] timestamp
           ]
       }

# creating questions
    1 - add question meta data to content.json as a key: value pair within the dictionary
        use the following format:
        question title: [
                topic,                                  #str
                question OR filepath to <question.txt>, #str                        see step 2
                answer,                                 #str
                explanation,                            #str                        start value = __no explanation__
                notes,                                  #str                        start value = __no notes__
                confidence value                        #int                        start value = 0
                streak,                                 #int                        start value = 0
                timestamp.                              #str | None                 start value = null
            ]

    2 - the user can either place the question directly in content.json, or, 
      - if the user wishes to create a question body with multiple lines, formatting etc, the body of a question can be stored in the questions/ directory as a .txt file
        * navigate to directory /questions
        * create a new text file (format -> x.x_question_title.txt)
        * add the filepath to content.json

# question confidence
    - each question stores a 'confidence value' which represents the user's confidence in answering the question correctly.
    - this value is stored in the question meta data i.e. content.json in 'question title[5]'
    - the conficence value can range from 0 to 10. 0 being very unconfident, 10 being very confient
    - when crating a new question, the user should start with a default value of 5
    - when the user submitts an answer to a question, the confidence value is updated based on whenther said question was answered correctly or incorrectly
    - to see how the new confidence value is calculated, inspect the below functions located in main.py
        * subtract_confidence()
        * add_confidence()

    ### in a future update, use a question's confidence value to influence the probabily that said question will be called in the program
