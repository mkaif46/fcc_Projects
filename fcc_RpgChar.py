# Build an RPG Character
# In this lab you will practice the basics of Python by building a small app that creates a character for an RPG adventure.

# Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

# User Stories:

# You should have a function named create_character.
# The function should accept, in order, a character name followed by three stats: strength, intelligence, and charisma.
# The character name should be validated:
# If the character name is not a string, the function should return The character name should be a string.
# If the character name is an empty string, the function should return The character should have a name.
# If the character name is longer than 10 characters, the function should return The character name is too long.
# If the character name contains spaces, the function should return The character name should not contain spaces.
# The stats should also be validated:
# If one or more stats are not integers, the function should return All stats should be integers.
# If one or more stats are less than 1, the function should return All stats should be no less than 1.
# If one or more stats are more than 4, the function should return All stats should be no more than 4.
# If the sum of all stats is different than 7, the function should return The character should start with 7 points.
# If all values pass the verification, the function should return a string with four lines:
# the first line should contain the character name
# lines 2-4 should start with the stat abbreviation, STR, INT or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10. Example: if the value of strength is 3 there must be 3 full dots followed by 7 empty dots. The dots are given in the editor.
# Here's the string that should be returned by create_character('ren', 4, 2, 1):

# ren
# STR ●●●●○○○○○○
# INT ●●○○○○○○○○
# CHA ●○○○○○○○○○
# NOTE: while str and int are common abbreviations for the stats, remember that those are reserved keywords in Python and should not be used as variable names.

# Tests:
# Waiting:1. You should have a function named create_character.
# Waiting:2. When create_character is called with a first argument that is not a string it should return The character name should be a string.
# Waiting:3. When create_character is called with a first argument that is a string it should not return The character name should be a string.
# Waiting:4. When create_character is called with a first argument that is an empty string, it should return The character should have a name.
# Waiting:5. When create_character is called with a first argument that is not an empty string, it should not return The character should have a name.
# Waiting:6. When create_character is called with a first argument that is longer than 10 characters it should return The character name is too long.
# Waiting:7. The create_character function should not say that the character is too long when it's not longer than 10 characters.
# Waiting:8. When create_character is called with a first argument that contains a space it should return The character name should not contain spaces.
# Waiting:9. When create_character is called with a first argument that does not contain a space it should not return The character name should not contain spaces.
# Waiting:10. When create_character is called with a second, third or fourth argument that is not an integer it should return All stats should be integers.
# Waiting:11. When create_character is called with a second, third and fourth argument that are all integers it should not return All stats should be integers.
# Waiting:12. When create_character is called with a second, third or fourth argument that is lower than 1 it should return All stats should be no less than 1.
# Waiting:13. When create_character is called with a second, third and fourth argument that are all no less than 1 it should not return All stats should be no less than 1.
# Waiting:14. When create_character is called with a second, third or fourth argument that is higher than 4 it should return All stats should be no more than 4.
# Waiting:15. When create_character is called with a second, third and fourth argument that are all no more than 4 it should not return All stats should be no more than 4.
# Waiting:16. When create_character is called with a second, third or fourth argument that do not sum to 7 it should return The character should start with 7 points.
# Waiting:17. When create_character is called with a second, third and fourth argument that sum to 7 it should not return The character should start with 7 points.
# Waiting:18. create_character('ren', 4, 2, 1) should return ren\nSTR ●●●●○○○○○○\nINT ●●○○○○○○○○\nCHA ●○○○○○○○○○.
# Waiting:19. When create_character is called with valid values it should output the character stats as required.

full_dot = '●'
empty_dot = '○'


def create_character(name,strength,intelligence,charisma):
    if not isinstance(name,str):
        return "The character name should be a string."
    elif len(name) == 0:
        return "The character should have a name."
    elif len(name)>10:
        return "The character name is too long."
    elif " " in name:                                                    # the isspace() check if string is only space.....not if it have space or not
        return "The character name should not contain spaces."
    stats = (strength,intelligence,charisma)
    if not all(isinstance(stat, int) for stat in stats):                #if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers."
        
    if any(stat < 1 for stat in stats):                              #if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1."
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4."
    if not (strength+intelligence+charisma) == 7:
        return "The character should start with 7 points."
    
    
    full_dot1=full_dot*strength
    full_dot2=full_dot*intelligence
    full_dot3=full_dot*charisma

    emptydot1= empty_dot*(10-strength)
    empty_dot2=empty_dot*(10-intelligence)
    empty_dot3=empty_dot*(10-charisma)
    
    return f'''{name}
STR {full_dot1+emptydot1}
INT {full_dot2+empty_dot2}
CHA {full_dot3+empty_dot3}'''
    
    

result = create_character("ren",4,2,1)
print(result)







# full_dot = '●'
# empty_dot = '○'


# def create_character(name, strength, intelligence, charisma):

#     # Validate character name
#     if not isinstance(name, str):
#         return "The character name should be a string."

#     if name == "":
#         return "The character should have a name."

#     if len(name) > 10:
#         return "The character name is too long."

#     if " " in name:
#         return "The character name should not contain spaces."

#     # Validate stats
#     stats = (strength, intelligence, charisma)

#     if not all(isinstance(stat, int) for stat in stats):
#         return "All stats should be integers."

#     if not all(stat >= 1 for stat in stats):
#         return "All stats should be no less than 1."

#     if not all(stat <= 4 for stat in stats):
#         return "All stats should be no more than 4."

#     if sum(stats) != 7:
#         return "The character should start with 7 points."

#     # Build stat bars
#     str_bar = full_dot * strength + empty_dot * (10 - strength)
#     int_bar = full_dot * intelligence + empty_dot * (10 - intelligence)
#     cha_bar = full_dot * charisma + empty_dot * (10 - charisma)

#     return f"""{name}
# STR {str_bar}
# INT {int_bar}
# CHA {cha_bar}"""


# # Example
# result = create_character("ren", 4, 2, 1)
# print(result)












# full_dot = '●'
# empty_dot = '○'


# def create_character(name, strength, intelligence, charisma):

#     if not isinstance(name, str):
#         return "The character name should be a string."

#     elif len(name) == 0:
#         return "The character should have a name."

#     elif len(name) > 10:
#         return "The character name is too long."

#     elif " " in name:
#         return "The character name should not contain spaces."

#     stats = (strength, intelligence, charisma)

#     if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
#         return "All stats should be integers."

#     if strength < 1 or intelligence < 1 or charisma < 1:
#         return "All stats should be no less than 1."

#     if strength > 4 or intelligence > 4 or charisma > 4:
#         return "All stats should be no more than 4."

#     if (strength + intelligence + charisma) != 7:
#         return "The character should start with 7 points."

#     full_dot1 = full_dot * strength
#     full_dot2 = full_dot * intelligence
#     full_dot3 = full_dot * charisma

#     empty_dot1 = empty_dot * (10 - strength)
#     empty_dot2 = empty_dot * (10 - intelligence)
#     empty_dot3 = empty_dot * (10 - charisma)

#     return f'''{name}
# STR {full_dot1 + empty_dot1}
# INT {full_dot2 + empty_dot2}
# CHA {full_dot3 + empty_dot3}'''


# result = create_character("ren", 4, 2, 1)
# print(result)

