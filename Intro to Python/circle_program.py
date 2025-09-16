# prompt user for name, units, and radius, then print message with calculated area and circumference
# Reagan Hedman
# 9/11/25
import math

# prompt user for first and last name
firstName = input('Please type first name here: ')
lastName = input('Please input last name here: ')

# format names to be all lowercase with a capitalized first letter
firstName = firstName.lower().title()
lastName = lastName.lower().title()

# welcome message
print('\nWelcome, {} {}. This is a Python program. :)'.format(firstName, lastName))

# prompt user for units and radius
units = input('\n{}, enter the units: '.format(firstName))
units = units.lower()
radius = float(input('{}, enter your radius in {}: '.format(firstName, units)))

print('\nThank you, {}. Your radius is now {:.2f} {}. \nCalculating the area and the circumference now...'.format(firstName, radius, units))

# calculate area and circumference
area = (math.pi * radius**2)
circumference = (math.pi * 2 * radius)

# final message with area and circumference calculations
print('\nFor a radius of {:.2f} {}, the area is {:.3f} {}^2, while the circumference is {:.3f} {}.'.format(radius, units, area, units, circumference, units))
print('Thank you, {} {}!'.format(firstName, lastName))