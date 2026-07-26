print('''Hello World''')
# in python string is defined using single quptes double coutes and for long paragraphs three coutes are used unlike in java where string is defined using
#only double coutes
#Variable
x = 10 #x is variable and we are passing/store 10 in it and we not defined what x is
b = 5
#variable always start with alphabat

print(x,b)
num1 = True
num1 = 10.23
print(num1)
#Integer data type
print(type(b))
print(type(x))
#Float
print(type(num1))
#Complex j is imaginary
c=2+3j
print(type(c))

str1="Hello, New string@1234" #character wise detect
print(str1)
print(type(str1))
#list
list1 = ["Aman", "Raman", "Amit"] #in list single is detected, like here 3 individual values
print(list1)
list1 = ["Aman", "Raman", "Amit", "Aman"]
print(list1)
#
#In list we can change the data, instead of AMan we can later edit it to new name as its mutable data

#in tuple we canot change data
tup = ("1","2","3","2")
print(tup)
print(type(tup))
tup = ("1","2","3","2","10")
print(tup)
list1 = ["Aman", "Raman", "Amit"]
list1.append("Rahul")
print(list1)
#tup.append("23") #with tupple append not work as in tupple we can not chage data
#print(tup)

#SET no sequence and no duplicate values

set1 = {1,23,45,5,5,6,7,23}
print(set1)
print(type(set1))

set1.add(80)
print(set1)

#Dictonary data in key value pair

dic1 = {
    "name":"Ujwal",
    "age": 23,
    "email": "ujwalrockstar123@gmail.com"
}
print(dic1)

print (set1)


#Next topic Operator