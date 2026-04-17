#unction that accepts two parameters: a list of countries and the country to be searched and return the index of the country if found

def find_country(countries, search):
    if search in countries:
        return countries.index(search) #this returns the index of the country
    else:
        return "Not found in list!"

#country list
countries = ["nepal", "japan", "usa", "china", "russia"]

name = input("Enter name of country to search: ")
result = find_country(countries, name.lower())

if result == "Not found in list!":
    print(result)
else:
    print(f"The index of the country is: {result}")

