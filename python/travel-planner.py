#===========================================================================#
# File: travel-planner.py
# Author: Sava Maksimović
# Created: 9 Decembar 2026
# Description: Fullfill the user stories and get all tests to pass to complete
#  the lab at FreeCodeCamp for the Python certification.
# Usage: Self Learning - Certification lab for FreeCodeCamp.
# License: MIT
# Notes:
# GitHub: https://github.com/savancd
#===========================================================================#

"""

Objective: Fullfill the user stories and get all tests to pass to complete the lab at FreeCodeCamp
		for the Python certification.
"""

# constants
SHORT_TRIP_MAX_MI = 1
MEDIUM_TRIP_MAX_MI = 6

# setting up variables
distance_mi = 3
is_raining = True
has_bike = True
has_car = True
has_ride_share_app = True

if not distance_mi:  # first checking for falsy value
	print(False)
elif distance_mi <= SHORT_TRIP_MAX_MI: # first checking the lowest
	if distance_mi and not is_raining:
		print(True)
	else:
		print(False)
elif distance_mi <= MEDIUM_TRIP_MAX_MI and has_bike:
	if not is_raining:
		print(True)
	else:
		print(False)
elif distance_mi > MEDIUM_TRIP_MAX_MI:
	if has_ride_share_app or has_car:
		print(True)
	else:
		print(False)
else:
	print(False)
