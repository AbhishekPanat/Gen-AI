with open("prompt.txt" , "a") as file:
   file.write("\nGenAI is used to generate new content.")
   

with open("prompt.txt", "r") as file:
    context = file.read()
    print(context)   