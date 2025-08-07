#which number is even

lst_numbers=[1,2,5,7,9,10]

lst_output=[]

for ele in lst_numbers:
    print("inside for loop",ele)
    if(ele%2==0):
        print("inside if",ele)
        lst_output.append(ele)

print(lst_output)


######################################Slicing #######################################################
lst_numbers=[1,2,5,7,9,10]
print(lst_numbers[1:3])  #slicing

print(lst_numbers[2:9])

####################################string Slicing ###################################################
a="This is Chaitanya"

print(a[1:5])

a="This is Chaitanya|"

print(a[0:-1])

a="~This is Chaitanya|"

print(a[1:-1])

############################################### Special character######################################

str_input="~This is # Chaitanya|"

str_input_remove_sp=str_input[1:-1]

print("str_input_remove_sp",str_input_remove_sp)

lst_input_remove_hash=str_input_remove_sp.split("#")
print("str_input_remove_hash",lst_input_remove_hash)

str_input_remove_hash="".join(lst_input_remove_hash)

print(str_input_remove_hash)

#split: string to list
#join: list to string

#HW-> Remove # from the str_input="~This is # Chaitanya|"
# 1. for loop
# 2. check if we have any hash not.





lst_a=['This is ', ' Chaitanya']

str_a=""

for ele in lst_a: #'This is '
    str_a=str_a+ele

print(str_a)






######################################Dictionary #################################################

dict_a={"name":"Chaitanya","dept":"IT"}


# #SQl
# Name,dept
#
# dict_sql={"name":["Chaitanya","Sumit"],"dept":["IT","CS"]}

















dict_a={"name":"Chaitanya","dept":"IT"}
print(dict_a["name"])
print(dict_a["dept"])



for ele in dict_a:
    print(ele) #keys
    print(dict_a[ele]) #values

#IT: welcome Name

for ele in dict_a: # 2 keys
    if(dict_a[ele]=="IT"):
        print("welcome chaitanya")






#
lst_a=["Chaitanya","IT"]
dict_a={}
#"Name","dept"
dict_a["Name"]=lst_a[0]
dict_a["dept"]=lst_a[1]

print(dict_a)

dict_a=lst_a[0]
print(dict_a)

a=lst_a[0]


#
#str_a=


