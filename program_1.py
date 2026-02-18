# Name: Ariana Fafach
# Date: 2/17/2026
# Title: Program #1: Kilometer Converter


# Program #1: Kilometer Converter
# Write a program that asks the user to enter a distance in kilometers, 
# then converts that distance to miles.  The conversion formula is as follows:  
# Miles = kilometers x 0.6214.   
# The conversion must be done as a function with input and output.

# Get the number of kilometers.
kilometers = float(input("Enter the number of kilometers: "))

def kilometer_conversion(kilometers):    
    miles = 0.0
    ######################

    # Convert kilometers to miles
    miles = kilometers * 0.6214

    # Display number of miles
    print(f"That would be {miles:,.4f} miles.")
    
    ######################    


    # Return the variable to the calling function
    return miles

#### This piece of the code has been done for you,
#### you only need to worry about the actual kilometer
#### conversion logic in the kilometer_conversion function
if __name__ == '__main__':

    # Call kilometer_conversion, don't forget to pass in the kilometer parameter!
    kilometer_conversion(kilometers)
