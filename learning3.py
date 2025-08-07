dict_a={"Name":"Ram","Age":2}
print(dict_a["Name"])
dict_a["salary"]=10000


for ele in dict_a: #Name, Age
    print(ele)

# character frequency of any string

str_a="This is Chaitanya"
#
# Output:
# {"t":2
# "h":2
# "i":3
#  }

str_a=str_a.lower()
dict_a={}

for ele in str_a:  #{"t":1,"h":1,"i":2,"s":1," ":1,"}
    if(ele in dict_a):
        dict_a[ele]=dict_a[ele]+1

    else:
        dict_a[ele]=1

print(dict_a)


#HW 1 :
lst_a=["Ram","Mahesh","Shyam","Ram","Mahesh","Sita","Ram","Shyam","Mukesh"]
#Word frequency

str_a="Ram Mahesh Shyam Ram Mahesh Sita Ram Shyam Mukesh"
lst_a=str_a.split(" ")

#HW 2:
#Quiz System

dict_questions={"What is the capital of India":"Delhi","How many planets we have":8, "How many states in india?":28,"Where is charminar":"Hyderabad"}

score=0
str_user=input("How many states in india?")
print("user inputs",str_user)



#Tuple
#Set

tup_a=(1,2,3,4,5,6)

#List is mutable and tuple is immutable

lst_a=[1,2,3,4,5,6]

lst_a[2]=100

print(lst_a)



tup_a=(1,2,3,4,5,6)
#tup_a[2]=100

print(tup_a)

tup_credentials=("1","sumit03")


# for ele in tup_a:
#     if(5 in tup_a):
#         print("Yes it exists")


#Set
# does not store any duplicate values
# Displpay the Unique values.
# Comparison of two simiplar data structure

set_a={1,2,3,2,2,34,3,1,2}
print(set_a)


lst_a=["Sumit","Mahesh","Sumit"]
set_a=set(lst_a)
print(set_a)
print(list(set_a))

set_a={1,2,3,2,2,34,3,1,2,6,5}
set_b={5,2,3,2,2,34,3,1,2}

print(set_a-set_b) #Values which are present in set a and that does not present in set b

print(set_b-set_a)  #Values which are preset in set b and that does not exist in set a


#List
#Dictionary
#tuples
#Set


