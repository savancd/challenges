#===========================================================================#
# File: make-shirt2.py
# Author: Sava Maksimović
# Created: 08 November 2026
# Description: Writting function that accept a size and text of a message
# Usage: Self Learning Challenge.
# License: MIT
# Notes:
# GitHub: https://github.com/savancd
#===========================================================================#

LARGE = "Large"
MEDIUM = "Medium"
SMALL = "Small"

# defining the function
def make_shirt(size, text="I love Python."):
	"""accepting the size and text on the shirt"""
	print(f"Size of the shirt is {size}")
	return text

def main():
	print(20 * "=")

	# printing the messages on the start of program
	print(f"What is the size of the shirt? ")
	print(f"You have choices of: {LARGE}, {MEDIUM}, {SMALL}")

	print(20 * "=")
	# getting user input 
	user_choice = input(f"Your choice: ").lower()
	# empty line for separation
	print()

	# if the user choice is large then it will print default message from  parameter
	if user_choice == "large":
		print(f"This is {LARGE} shirt!")
		# getting LARGE and generic message from parameter
		large_shirt = make_shirt(LARGE)
		print(large_shirt)
	elif user_choice == "medium":
		print(f"This is {MEDIUM} shirt!")
		# getting medium size and generic message
		medium_shirt = make_shirt(MEDIUM)
		print(medium_shirt)
	else:
		# if the user type anything else except large or medium will print other message passed in small
		small =	make_shirt(SMALL, "This is other message!")
		print(small)

if __name__ == "__main__":
	main()
