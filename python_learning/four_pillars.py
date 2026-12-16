# LIST - A list stores multiple values in an ordered, mutable collection

from unittest import result


students= ["Rahul", "Samay", "Amit"]

#print(students)

print(students[0]) # Access by its index: Rahul
print("Amitttttt" in students) # membership: True


students.append("Tanmay")
students.remove("Rahul")
students.insert(1, "Karan") # add to a particular index

print(students)

number = {10,20,30,20,10}
print(number)


student= {
    "name" : "Samay Raina",
    "age" : 29,
    "course" : "Comedian"
}

print(student["name"])

student["email"] = "samay@gmail.com"

print(student)

print("BREAK")

student["age"] = 25

print(student)

request_date = {
    "model" : "gpt-model",
    "messages" : [
        {
            "role" : "user",
            "content" : "Explain Gen-AI"
        }
    ]
}

def greet(name):
    #print("Welcome to an awesome class on Gen-AI")
    print(f"Hello {name}")

greet("Rahul")
greet("Samay")

# FUNction retunring


def add(a, b):
    return a + b

result = add(10,20)
print(result)



# REAL LIFE GEN-AI

def create_prompt(question):
    prompt = f"""
    You are a Python Teacher. Explain the questions:{question}
    """

    return prompt

user_question = "What is Python?" # UI
resultOnChat = create_prompt(user_question)
print(resultOnChat)