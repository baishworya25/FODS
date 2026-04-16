'''
This script searches for a specific country in a predefined list.
If found, it returns the zero based index (position);
otherwise, it returns a 'Not found' message.
'''
def find_country(country_list, target):
    # check if the tarhet string exists anywhere in the list
    if target in country_list:
        # return the numerrical index where the target is first located
        return country_list.index(target)
    # If the if condition is false, return a user friendly error message
    return "Not found in List"

# A static list of countries to search through
countries = ["Nepal", "Uk", "USA", "Canada"]

# prompt the user for a country name (case sensitive)
search = input("Enter country to search: ")
# Call the function and print the returned indec or error string
print(f"Result: {find_country(countries, search)}")