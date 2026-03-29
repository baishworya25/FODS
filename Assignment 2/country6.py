def find_country(country_list, target):
    if target in country_list:
        return country_list.index(target)
    return "Not found in List"

countries = ["Nepal", "Uk", "USA", "Canada"]
search = input("Enter country to search: ")
print(f"Result: {find_country(countries, search)}")