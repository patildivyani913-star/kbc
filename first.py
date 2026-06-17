questions = [
    ["Which language was use to create facebook?","python","French","javaScript","php","None",4],
    ["Who create python","Dennis Pitchie","guido van rossum","james gosling","bjarne stroustrup","None",2],
    ["What does HTML stands for?","hyper text markup language","markup language","hyper text","text language","None",1],
    ["Which language was use to create facebook?","python","French","javaScript","php","None",4],
    ["Which language was use to create facebook?","python","French","javaScript","php","None",4],
    ["Which language was use to create facebook?","python","French","javaScript","php","None",4],
    ["Which language was use to create facebook?","python","French","javaScript","php","None",4]


]

levels =  [1000,2000,3000,5000,]

money = 0

for i in range(0,len(questions)):
    question = questions[i]

    print(f"\n question for Rs.{levels[i]}\n")
    print(question[0])
    print(f"1.{question[1]}  2.{question[2]}")
    print(f"3.{question[3]}  4.{question[4]}")

    reply = int(input("Enter your answer with the option number only"))

    if reply == question[-1]:
        print(f"Corrent Answer,you have won Rs.{levels[i]}")

        money = levels[i]

        if i == 2:
            money = 3000

        elif i == 4:
            money = 10000

        elif i == 6:
            money == 30000

    else:
        print("Wrong Answer!")
        break

print(f"you have won money which is{money}")



