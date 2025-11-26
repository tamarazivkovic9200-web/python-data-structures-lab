# Exercise 1:

def manage_students():
    students = ["Tamara", "Megan", "Lara"]

    first_student = students [1]
    last_student = students [-1]

    return first_student, last_student

print('Exercise 1:', manage_students())

# Exercise 2:

def combine_foods():
    foods = ("sarma", "turšija", "pečenje")  

    meal = ""

    for food in foods:   
        meal += food + " "

    return meal.strip()   


print('Exercise 2:', combine_foods())  

# Exercise 3:

def slice_foods():
    foods = ("sarma", "turšija", "pečenje", "pita")

    last_two_foods = foods[-2:]

    return last_two_foods


print('Exercise 3:', slice_foods())

# Exercise 4: 


def hometown_info():
   
    home_town = {
        "city": "Podgorica",
        "state": "Montenegro",
        "population": 623633
    }

    
    home_town_message = (
        f"I was born in {home_town['city']}, {home_town['state']} - "
        f"population of {home_town['population']}"
    )

    return home_town_message


print('Exercise 4:', hometown_info())

# Exercise 5:

def list_home_town_items():
    home_town = {
        "city": "Podgorica",
        "state": "Montenegro",
        "population": 623633
    }

    home_town_items = []  

   
    for key, value in home_town.items():
        home_town_items.append(f"{key} = {value}")

    return home_town_items


print('Exercise 5:', list_home_town_items())

# Exercise 7:

def filter_foods_with_a():
    foods = ("sarma", "tortilla", "pečenje", "pasta", "hleb")

    foods_with_an_a = [food for food in foods if 'a' in food.lower()]

    return foods_with_an_a


print('Exercise 7:', filter_foods_with_a())
