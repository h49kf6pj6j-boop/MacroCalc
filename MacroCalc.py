import json
import numpy as np


def CheckAnswer(question, expected, datatype="str"):
    while True:
        if expected == None:
            answer = input(f"{question} | DataType: {datatype} | Your answer: ")
        else:
            answer = input(f"{question} | Expected: {expected} | DataType: {datatype} | Your answer: ")

        try:
            if datatype == "float":
                answer = float(answer)
            elif datatype == "int":
                answer = int(answer)
        except ValueError:
            print(f"Error | Expected a number | Got: {answer}")
            continue

        if expected is None or answer in expected:
            return answer

        print(f"Error | Expected: {expected} | Got: {answer}")

def ReadJson():
    with open("DataBase.json", "r") as file:
        DataBase = json.load(file)

    return DataBase

def GetFood():
    # name = str(input("Name: "))
    name = CheckAnswer("Name", None)
    # calories = float(input("Calories per 100g: "))
    calories = CheckAnswer("Calories per 100g", None, "float")
    # protein = float(input("Protein per 100g: "))
    protein = CheckAnswer("Protein per 100g", None, "float")
    # carbs = float(input("Carbs per 100g "))
    carbs = CheckAnswer("Carbs per 100g", None, "float")
    # fat = float(input("Fat per 100g "))
    fat = CheckAnswer("Fat per 100g", None, "float")

    return name, calories, protein, carbs, fat

def WriteJson():
    with open("DataBase.json", "r") as file:
        DataBase = json.load(file)

    name, calories, protein, carbs, fat = GetFood()

    print(f"{name} | Calories: {calories} | Protein: {protein} | Carbs: {carbs} | Fat: {fat}")
    while True:
        # answer = input("Does that look right? (Y/n) ")
        answer = CheckAnswer("Does that look right?", ["Y", "y", "N", "n", ""])

        if answer == "Y" or answer == "y" or answer == "":
            break
        else:
            name, calories, protein, carbs, fat = GetFood()
            print(f"{name} | Calories: {calories} | Protein: {protein} | Carbs: {carbs} | Fat: {fat}")
    
    DataBase[name] = {"calories": calories, "protein": protein, "carbs": carbs, "fat": fat}
    with open("DataBase.json", "w") as file:
        json.dump(DataBase, file, indent=4)

    return name, calories, protein, carbs, fat

def ChooseFood():
    DataBase = ReadJson()
    # DataBaseArray = np.array(list(DataBase))
    FoodNamesList = list(DataBase)
    DataBaseArray = np.asarray([
        [FoodNamesList[i], 
        DataBase[FoodNamesList[i]]["calories"], 
        DataBase[FoodNamesList[i]]["protein"], 
        DataBase[FoodNamesList[i]]["carbs"], 
        DataBase[FoodNamesList[i]]["fat"]] 
        for i in range(len(DataBase))], dtype=object)

    for i in range(len(DataBaseArray)):
        print(f"Index: {i} | Name: {DataBaseArray[i][0]} | Calories: {DataBaseArray[i][1]} | Protein: {DataBaseArray[i][2]} | Carbs: {DataBaseArray[i][3]} | Fat: {DataBaseArray[i][4]}")

    # index = int(input("Choose a food(index): "))
    index = CheckAnswer("Choose a food", range(len(DataBaseArray)), "int")
    # print(f"Name: {DataBaseArray[index][0]} | Calories: {DataBaseArray[index][1]} | Protein: {DataBaseArray[index][2]} | Carbs: {DataBaseArray[index][3]} | Fat: {DataBaseArray[index][4]}")

    return DataBaseArray[index][0], DataBaseArray[index][1], DataBaseArray[index][2], DataBaseArray[index][3], DataBaseArray[index][4]

def Calculate(name, calories, protein, carbs, fat):
    # weight = float(input(f"How many grams did you measure for {name}: "))
    weight = CheckAnswer(f"How many grams did you measure for {name}", None, "float")
    calories = calories * weight / 100
    protein = protein * weight / 100
    carbs = carbs * weight / 100
    fat = fat * weight / 100
    
    return calories, protein, carbs, fat

def main():
    DataBase = ReadJson()

    print(DataBase)
    # answer = input("You can choose between using an \n(0) existing food or \n(1) adding a new one.\nChoose an option: (0/1)")
    answer = CheckAnswer("Use existing food (0) or add a new one (1)", ["0", "1", ""])
    if answer == "0" or answer == "":
        name, calories, protein, carbs, fat = ChooseFood()
    else:
        name, calories, protein, carbs, fat = WriteJson()

    calories, protein, carbs, fat = Calculate(name, calories, protein, carbs, fat)
    print(f"Calories: {calories} | Protein: {protein} | Carbs: {carbs} | Fat: {fat}")

    input("Press any key to exit ")
    quit()

main()