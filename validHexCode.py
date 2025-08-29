import re

# Valid Hex Code
# Create a function that determines whether a string is a valid hex code.
# A hex code must begin with a pound key # and is exactly 6 characters in length.
# Each character must be a digit from 0-9 or an alphabetic character from A-F. All alphabetic characters may be uppercase or lowercase.

def isValidHexCode(potentialHex: str) -> bool:
    try:
        firstChar = potentialHex[:1]
        remainingChars = potentialHex[1:]
    except:
        return False
    if firstChar != '#':
        return False
    if len(remainingChars) != 6:
        return False
    if re.search(r'[G-Zg-z\W]', remainingChars):
        return False
    return True

isValidHexCode("#CD5C5C")
# output = True
isValidHexCode("#EAECEE")
# output = True
isValidHexCode("#eaecee")
# output = True
isValidHexCode("#CD5C58C")
# output = False
isValidHexCode("#CD5C5Z")
# output = False
isValidHexCode("CD5C&C")
# output = False
isValidHexCode("CD5C5C")
# output = False
