def discount(price,percent):
    final_price = price - (price * percent)
    return final_price

print(discount(100, 20))



def shipping_cost(price):
    if price >= 100:
        print("უფასო მიწოდება")
    else:
        print("მიწოდება ღირს 10 ლარი")
        
    
print(shipping_cost(20))



def  find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
print(find_max(10, 25, 15))
    
    
    
def check_password(password):
    if password == "python123":
        return "correct password"
    else:
        return "wrong password"
    
print(check_password("python123"))




def calculate_salary(hours, payment):
    return hours * payment


print(calculate_salary(40, 15))
        
        
    