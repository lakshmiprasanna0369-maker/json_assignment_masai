import json
#Task 1: Build JSON Structure
user_profile = {
    "name": "Lakshmi",
    "age" : "25",
    "email" : "lakshmiprasanna0369@gmail.com",
    "is_active": True,
    "skills": ["python", "AWS", "Devops"]
}
print("Task 1 output:")
print(json.dumps(user_profile, indent=4))


#Task 2: Parse API Response

api_response = '''
{
    "status" : "Success", 
    "data" : {
        "user_id" : 101, 
        "user_name" : "alex99",
        "score" : 87.53
        }
    }
    '''
parsed_data = json.loads(api_response)
username = parsed_data["data"] ["user_name"]
score = parsed_data["data"] ["score"]
print("\nTask 2 output:")    
print("Username:", username)
print("Score:", score)
print(f"User {username} scored {score:.1f} points")
    
    
#Task 3: Handle Nested JSON:

person_json = '''
{
  "name": "Priya",
  "address": {
      "city": "Bengaluru",
    "state": "Karnataka",
    "zip": "560001"
  }
}
'''

person = json.loads(person_json)

city = person["address"]["city"]
zip_code = person["address"]["zip"]

print("\nTask 3 Output:")
print("City:", city)
print("Zip Code:", zip_code)

# Add new key
person["address"]["country"] = "India"

print("\nUpdated JSON:")
print(json.dumps(person, indent=4))