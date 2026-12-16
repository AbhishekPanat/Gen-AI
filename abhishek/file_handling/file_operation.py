# r+ file operation
with open("prompt.txt", "r+") as file:
    print(file.read())     
    file.write("\n Hi, have a good day?")     

# w+ file operation
with open("prompt.txt", "w+") as file:
    file.write("\n Fresh Start")     
    file.seek(0)
    print(file.read())     