#  -01 print the twinkle twinkle little star poem

# print("""
# Twinkle twinkle little star.
# How I wonder what you are.
# Up above the world so high.
# Like a diamond in the sky.
# Twinkle twinkle little star.
# How I wonder what you are.

# Twinkle twinkle little star.
# How I wonder what you are.
# Up above the world so high.
# Like a diamond in the sky.
# Twinkle twinkle little star.
# How I wonder what you are.""")

#  -02  use REPL and print the table of 5

# for i in range(1, 11):
#     print(f"5 x {i} = {5 * i}")

# -03 install a external module and use it as of your interest
# import pyttsx3
# engine =pyttsx3.init()
# engine.say("Asslamu alaikum! How are you?")
# engine.runAndWait()


# -04  write a python program to print he content of the directory using the os module search online for the function hat does that.

# import os

# def print_directory_contents(path='.'):
#     """
#     Prints the contents of a directory.
#     :param path: directory path (default is current working directory)
#     """
#     try:
#         contents = os.listdir(path)
#         print(f"Contents of '{path}':")
#         for item in contents:
#             print(item)
#     except FileNotFoundError:
#         print(f"Error: The directory '{path}' does not exist.")
#     except NotADirectoryError:
#         print(f"Error: The path '{path}' is not a directory.")
#     except PermissionError:
#         print(f"Error: Permission denied for accessing '{path}'.")
#     except OSError as e:
#         print(f"An OS error occurred: {e}")

# if __name__ == "__main__":
    # You can replace '.' with any path you want to inspect
    # print_directory_contents(".")
