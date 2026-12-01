

def valid_name():
    is_valid = False
    while not is_valid:
        user_name = input("please enter your name: ")
        if user_name.strip().replace(" ","").isalpha():
            is_valid = True
        else: print("try agian.")
    return user_name
            

def valid_active():
    is_valid = False
    while not is_valid:
        user_input = input()
        if user_input.isalpha() and user_input in ["y","n"]:
            is_valid = True
        else: print("try agian.")
    return user_input == "y"


