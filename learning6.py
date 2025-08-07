##################################Zip ###############################################################

lst_a=[1,2,3,4,5]
lst_b=[5,6,7,8,9]

print(zip(lst_a,lst_b))

for ele1,ele2 in zip(lst_a,lst_b):
    print(ele1,ele2)

#10 columns
lst_expected_columns=["col1","col2","col3"]
lst_file_columns=["col1","col2","col3"]

for col1,col2 in zip(lst_expected_columns,lst_file_columns):
    if(col1==col2):
        print("next function")
    else:
        print("move to error folder")

###########################################Exceptional handling ##################################


def comparison_two_list(lst_a,lst_b):
    try:
        print(5/0)
        for col1, col2 in zip(lst_a, lst_b):
            if (col1 == col2):
                print("next function")
            else:
                print("move to error folder")

    except Exception as e:
        #raise e
        print("There is some technical issue. Please come  back later")

comparison_two_list([1,2,3],[1,2,3])






def more_examples():
    try:

        a=5
        b=6
        c = a + b
        print(c)


    except Exception as e:
        print("there is some issue")
        print(e)


#Anonymous Function or Lambda function in python

def sum(a):
    a=a+10
    return a

b=sum(10)
print(b)

b=lambda a:a+10
print(b(5))

#############################################################################################


#Bank Program


1. Credit

2. Debit

3. Bank Balance


{"Chaitanya":1000,"Sumit":500}

1. Chaitanya: credit amount of Rs 5000
2. Chaitanya: Bank Balance
3. Sumit: Credit the amount of Rs 1000
4. Sumit: Bank Balance
5. Sumit: Debit 500 rs
6. Sumit: Bank Balance
7, Chaitanya Debits: 200 Rss
8, Chaianya Bank Balance
9, Ram debits the amount of 1000 Rs
