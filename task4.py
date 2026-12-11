import json

try:
    with open("people.json","r")as f:
        data = json.load(f)
        adults = []
        
        for person in data:
            if person['age'] >= 18:
                adults.append(person)
                
        print(f"Removed: {len(data) - len(adults)}")
    
    with open("adults.json","w")as f:
        json.dump(adults,f,indent=2)

except FileNotFoundError:
    print("File doesn't exist")
    