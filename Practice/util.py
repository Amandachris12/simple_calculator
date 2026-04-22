#utility function for the calculator package 

def is_validate_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False
def is_even(number):
     return number % 2 == 0