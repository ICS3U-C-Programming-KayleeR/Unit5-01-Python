#!/usr/bin/env python3
# Created By: Kaylee R
# Date: 01, 12, 2026
# This program defines a function for
# calculating the temparature in degress
# fahrenheit


def calculate_temp():
    # get user temparature as celsius
    user_temp = input("Enter the temparature in degress celsius: ")

    # convert the data to an integer
    temp_cel = float(user_temp)

    # convert the te,parature to fahrenheit
    temp_fah = (9 / 5) * temp_cel + 32

    # display temparature in fahrenheit
    print("{} degress celsius is {:.2f} degress fahrenheit".format(temp_cel, temp_fah))


def main():
    # call the function
    calculate_temp()


if __name__ == "__main__":
    main()
