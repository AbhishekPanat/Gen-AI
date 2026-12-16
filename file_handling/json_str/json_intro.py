import json

student={
    "name": "Rahul",
    "age": 21
}

json_data = json.dumps(student)
# converts the py objexts into JSON formatted string dump s => dump to string
print(json_data)

print(type(json_data))

p_data = json.loads(json_data)
print(p_data["name"])

print(type(p_data))