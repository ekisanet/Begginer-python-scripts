food_joint={

'chapati':30,
'beans' :'grean',
'kales': 15,
'milk':'sour'

}

print(food_joint['chapati'])
food_joint['kales']=25
food_joint['milk']='fresh'
print(food_joint.keys())
print(food_joint.values())
for key,value in food_joint.items():
    print(f"{key}:{value}")
    