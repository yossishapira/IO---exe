# user_input = input("If you want to encrypt press 1,\n" 
# "If you want to read press 2: ")
# if user_input == "1":
#     code = input("Press cipher: ")
#     string = ""
#     for ch in code:
#         if ch.isupper():
#             signal = ord(ch) - 65
#             string += chr(90 - signal)
#         elif ch.islower():
#             signal = ord(ch) - 97
#             string += chr(122 - signal)
#         else:
#             string += ch

#     with open("secret.txt", "w") as f:
#         f.write(string)
#     print(string)
# elif user_input == "2":
#     f = open("secret.txt", "r") 
#     content = f.read()
#     f.close()
#     string = ""
#     for ch in content:
#         if ch.isupper():
#             signal = ord(ch) - 65
#             string += chr(90 - signal)
#         elif ch.islower():
#             signal = ord(ch) - 97
#             string += chr(122 - signal)
#         else:
#             string += ch
#     print(string)

