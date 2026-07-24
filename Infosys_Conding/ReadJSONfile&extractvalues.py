import  json
import json

json_data = '''
{
    "name": "Ashok",
    "age": 28,
    "city": "Hyderabad",
    "skills": ["Python", "Selenium", "API"]
}
'''

data = json.loads(json_data)

print(data["name"])
print(data["age"])
print(data["skills"][0])

with open("data", "r")as file:
    data = json.loads(file)

print(data)