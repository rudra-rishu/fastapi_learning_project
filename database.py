import json

db={}

with open ("data.json","r") as f:
    data=json.load(f)
    for i in data:
        db[i["id"]]=i


def save():
    with open ("data.json","w") as f:
        json.dump(list(db.values()),f, indent=4)

