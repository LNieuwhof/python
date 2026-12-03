import json
from modules.init import pause, is_email_validated

with open('quizGame/quiz.json', 'r') as file:
    quiz = json.load(file)

count = 0

# print(quiz[0]["name"])
# print(quiz[1]["name"])

#quiz[1].pop("name")
#quiz[1]["name"] = "koos"
#print(quiz)

tel = len(quiz)

#for i in range(tel):
for i, question in enumerate(quiz, start=0):
    print('=====================================================================')
    print('=                Please answer the following question',i+1,'            =')
    print('=====================================================================')
    print("Question:", quiz[i]["question"])
    print('')
    answer = quiz[i]["answer"].lower()
    print(F'a: { quiz[i]["choicea"]}')
    print(F'b: { quiz[i]["choiceb"]}')
    print(F'c: { quiz[i]["choicec"]}')
    print(F'd: { quiz[i]["choiced"]}')
    print("")
    
    getanswer= input("Answer:").lower()
    if getanswer == answer:
        print("Correct")
        count += 1
    else:
        print("False")
    
    pause()

print("===============")
print("Score:", count)
print("===============")