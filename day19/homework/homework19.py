def whatday(num):
    if num == 1:
        return "sunday"
    elif num == 2:
        return "monday"
    elif num == 3:
        return "tuesday"
    elif num == 4:
        return "wednesday"
    elif num == 5:
        return "thursday"
    elif num == 6:
        return "friday"
    elif num == 7:
        return "saturday"
    else:
        return "Wrong, please enter a number between 1 and 7"
    

    
print(whatday(7))
print(whatday(10))




def count_red_beads(n):
    if n < 2:
        return 0
    return (n - 2) * 2
        
        
        
        
def unique_in_order(sequence):
    result = []

    for item in sequence:
        if not result or item != result[-1]:
            result.append(item)

    return result

print(unique_in_order("asdassdasdwwe"))


 

def make_sedwech():
    print("bread")
    print("meet")
    print("tomeito")
    print("bread")
    
    
    
    
make_sedwech()




