"""
Name: Nicolás Boom
Description: Processes postal data to determine price
Bugs: None known
Date: 12/04/2026
Bonuses: None
    12/10/2026 2:50: Full post office assignment
    12/11/2026 9:30: Bug fix in price found for unmailable
"""


def get_type(length, height, thickness):
    """
        Description: takes the length, height, and thickness of the package to determine the type of package it is
        Uses no loops and returns no error.
    
        Parameters:
        - length: the length of the package
        - height: the height of the package
        - thickness: the thickness of the package
    
        Returns:
        - package_type: the type of the package, based off of the length, height, and thickness
    """

    if 3.5 <= length <= 4.25 and 3.5 <= height <= 6 and 0.007 <= thickness <= 0.016:
        package_type = "pc"
    elif 4.25 <= length <= 6 and 6 <= height <= 11.5 and 0.007 <= thickness <= 0.15:
        package_type = "lpc"
    elif 3.5 <= length <= 6.125 and 5 <= height <= 11.5 and 0.016 <= thickness <= 0.25:
        package_type = "e"
    elif 6.125 <= length <= 24 and 11 <= height <= 18 and 0.25 <= thickness <= 0.5:
        package_type = "le"
    elif length > 24 or height > 18 or thickness > 0.5 and (length + 2*height + 2*thickness) <= 84:
        package_type = "p"
    elif length > 24 or height > 18 or thickness > 0.5 and 84 < (length + 2*height + 2*thickness) <= 130:
        package_type = "lp"
    else:
        package_type = "un"

    return package_type

def get_zones(start_zip, end_zip):
    """
        Description: Takes the starting and ending zip codes to determine how many zones the package passes through
        Uses one for loop and returns no error.
    
        Parameters:
        - start_zip: the zip code from which the package starts
        - end_zip: the zip code to which the package will end
    
        Returns:
        - zones: the amount of zones the package goes through
    """

    zips = []
    for zip in [start_zip, end_zip]:
        if 1 <= zip <= 6999:
            zips.append("1")
        elif 7000 <= zip <= 19999:
            zips.append("2")
        elif 20000 <= zip <= 35999:
            zips.append("3")
        elif 36000 <= zip <= 62999:
            zips.append("4")
        elif 63000 <= zip <= 84999:
            zips.append("5")
        elif 85000  <= zip <= 99999:
            zips.append("6")

    zones = int(zips[0]) - int(zips[1])

    if zones < 0:
        zones = zones*-1
    
    return zones

def get_price(package_type, zones):
    """
        Description: Takes the package type and the amount of zones the package passes through to calculate the price of shipping that package
        Uses no loops and returns no error.
    
        Parameters:
        - package_type:  the type of the package, based off of the length, height, and thickness
        - zones: the amount of zones the package goes through
    
        Returns:
        - price: the price to send the package, based off of the package type and the amount of zones the package needs to travel through
    """

    if package_type == "pc":
        price = 0.2 + .03*zones
    elif package_type == "lpc":
        price = 0.37 + .03*zones
    elif package_type == "e":
        price = 0.37 + .04*zones
    elif package_type == "le":
        price = 0.6 + .05*zones
    elif package_type == "p":
        price = 2.95 + .25*zones
    elif package_type == "lp":
        price = 3.95 + .35*zones
    else:
        price = -1
        
    return price

def keep_going():
    """
        Description: asks the user if they want to keep going
        Uses a while loop and returns no error.
    
        Parameters:
        - None
    
        Returns:
        - True: the boolean that is returned if the user wants to keep playing
        - False: the boolean that is returned if the user doesn't want to keep playing
    """

    while True:
        keep_playing = input("Do you want to keep going? Enter 'yes' or 'no'. ").lower()

        if keep_playing == 'yes':
            return True
        elif keep_playing == 'no':
            return False
        else:
            print("Invalid response. Please try again below: ")

def main():
    print("""
There will be five input lines. Each line will contain 3 rational numbers and two strings
that represent, in order, the length, height, thickness, starting zip code and ending zip code of a piece of mail.""")
    
    while True:
        data = input("What is your data: ").split(",")

        try:
            for data_point in data:
                if float(data_point) <= 0:
                    print("Make sure all your inputted numbers are greater than or equal to zero. Please try again below: ")
                    main()

        
            package_type = get_type(float(data[0]), float(data[1]), float(data[2]))
            zones = get_zones(int(data[3]), int(data[4]))
        except:
            print("Invalid response. Please try again below..: ")
            continue
        if zones == -1:
            print("UNMAILABLE")
            continue

        price = get_price(package_type, zones)

        if price == -1:
            print("UNMAILABLE")
        else:
            print(price)

        if not keep_going():
            break


main()