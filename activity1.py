# 1. Your dictionary
dictionary={"name":"gaurish","class": 7,"my_name": "gaurish","gender":"male","school":"Jphs","city":"jaipur"}
target="gaurish"
count=0
for item in dictionary.values():
    if item==target:
        count=count + 1
print(count)
