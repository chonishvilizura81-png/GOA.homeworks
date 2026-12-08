def converter(mpg):
    return round(mpg * 1.609344 / 4.54609188, 2)




def find_needle(haystack):
    for i in range(len(haystack)):
        if haystack[i] == "needle":
            return "found the needle at position" + str(i)
        
        
        
        




