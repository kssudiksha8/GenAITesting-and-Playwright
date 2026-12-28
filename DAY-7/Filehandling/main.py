import json

test_cases={
    "id":"TC_001",
    "title":"verify login success",
    "preconditions":"chrome browser",
    "steps":"open-click-insert-check",
    "expected":"login success"
}

#store data in JSON file
with open("test.json","w") as f:
    json.dump(test_cases, f, indent=2)

print("data saved")

#Load the data from file
with open("test.json","r") as f:
    loaded_data=json.load(f)

print("ID: ",loaded_data["id"])
print("title: ",loaded_data["title"])
