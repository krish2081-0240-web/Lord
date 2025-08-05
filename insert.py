fruits=["apples","oranges","grapes"]
fruits.insert(1,"banana")
print(fruits)





fruits=["apples","oranges","grapes","oranges"]
fruits.remove("oranges")
print(fruits)
#logic to remove any fruits if there are mor 100 furits




fruits=[]
fruits.append("apple")
print(fruits)
fruits.append("banana")
print(fruits)
fruits.append("cherry")
print(fruits)






number=[10,30,45,30,50]
number.sort
print (number)




number=[10,30,45,30,50]
number.sort(reverse=True)
print (number)





fruits=["apples","oranges","grapes","oranpes","Apple","aaPles"]
fruits.sort()
print(fruits)



matrix=[

    [1,2,3],
    [4,5,6],
    [7,8,9]
]#sum of 1-5-9 diagonal
total=0


for row in matrix:
    for item in row:
        total+=item
print(total)
    



fruits=["apples","oranges","grapes","Apple","pine"]
new_list=["a"in fruit for fruit in fruits]
if True:
    new_list=[fruit for fruit in fruits if "a" in fruit]
    print(new_list)
    





    number=[1,2,3,4,5,6,7,8,9]
    output=["even"if i%2==0 else "odd"for i in number]
    print(output)



   
    tup=("ram","shyam","hari")
    print(type(tup))





    tup=("ram","shyam","hari","abc")
    value1,value2,value3,value4=tup
    print(value2)





    tup=("ram","shyam","hari","abc")
    value1,value2,*value3=tup
    print(value3)








