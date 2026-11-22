games = ["minecraft","GTA6","frostborn",]
games.append("mobile legends")
print(games)

guests = ["gela","giorgi","amirani","zura","gurami"]
print(len(guests))
guests.append("Shalva")
print(guests)

shopping_lists = ["apple","banana","meet","avokado","breed"]
shopping_lists.pop(4)
shopping_lists.append("nuts")
shopping_lists.append("butter")
print(shopping_lists)

students = ["giorgi","nika","mate","Shalva","dima","vaxo"]
print(len(students))
students.pop(3)
students.append("gurami")
students.append("zura")
print(students)
print(len(students))




def menage_lists():
    numbers = [10, 20, 30,]
    
    new_numbers = int(input("enter your numbers: "))
    
    numbers.append(new_numbers)
    
    numbers.pop()
    
    lenght = len(numbers)
    
    print("final numbers",numbers)
    print("list lenght",lenght)
    
    
    
menage_lists()