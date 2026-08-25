weeks = str(input())

match weeks:
    case "Monday":
        print("The selected day is monday")
    case "Tuesday":
        print("The selected day is tuesday")
    case "Wednesday":
        print("The selected day is wednesday")
    case "Thursday":
        print("The selected day is thursday")
    case "Friday":
        print("The selected day is friday")
    case "Saturday":
        print("The selected day is saturday")
    case "Sunday":
        print("The selected day is sunday")
    case _:
        print("This does not fall under the range of days")