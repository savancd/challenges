#===========================================================================#
# File: describe_city.py
# Author: Sava Maksimović
# Created: 20 Novembar 2026
# Description: Writting a program that accepts the name of a city and its country
# Usage: Self Learning Challenge.
# License: MIT
# Notes:
# GitHub: https://github.com/savancd
#===========================================================================#

# importing library
import json

# loading the file with cities
with open("describe_city.json", "r") as f:
	data = json.load(f)

# pulling separate names of the cities
def city(name):
	for n in data["cities"]:
		if n["name"].lower() == name.lower():
			return n
	return None

# getting entire list from json file
reykjavik = city("Reykjavik")
paris = city("Paris")
tokyo = city("Tokyo")

#print(reykjavik)

default_country = data["default_country"]
#print(default_country)

# defining the function for the city
def describe_city(name, country=default_country):
	# It must be return or else it's gonna print "none" at the end
	return f"The name of the city is {name} and the country is {country}"

# defining the main
def main():
	# Pulling description of the file that is in JSON
	data_description = data["description"]
	# printing description in the file
	print(data_description)
	print("\n", 50 * "=")

	# taking from a JSON file only a name of the city
	paris_city = paris["name"]
	tokyo_city = tokyo["name"]
	reykjavik_city = reykjavik["name"]

	# getting the countries that are city in
	france = paris["country"]
	japan = tokyo["country"]
	island = reykjavik["country"]

	describe_cities = describe_city(reykjavik_city)
	print(describe_cities)
	describe_cities = describe_city(paris_city, france)
	print(describe_cities)
	describe_cities = describe_city(tokyo_city, japan)
	print(describe_cities)

if __name__ == "__main__":
	main()
