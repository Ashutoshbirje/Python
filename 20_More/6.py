d = {"name": "ASHU", "age": 20, "Hobby": "Playing"}
print(d)

search_key = 'age'
default_value = 'Key not found'
result = d.get(search_key, default_value)
print(f'The value for key "{search_key}" is: {result}')

d["Language"] = "Python"
print(d)

d.__delitem__('age')
print(d)

p = d.copy()
print(p)

print(f"Length of the dictionary: {len(d)}")

del d
print("The dictionary 'd' has been deleted.")
