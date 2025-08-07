#HW: We have to build the calculator using Class and methods
#HW: We have to build the chatbot

dict_a={"hi":"hello, how are you?","bye":"Bye, Have a great day ahead","can you teach me Python?":"Yes, why not? python.com"}

#input()

def add(num1,num2):
    sum=num1+num2
    return sum



# result=add(2,8)
# print(result)

# operaton=input("what operation you want to perform?")




###########################################Class ######################################################

# 1. It has multiple functions which has relatable operatons
# 2. Complete class can be reused

#How to use the function with in class outside.

class Calculator:

    def add(self,num1,num2):
        sum=num1+num2
        return sum

    def invoice(self,result):
        return result
    # def substract(self):
    # def division(self):
    # def multiplication(self):
    #def saveResultsInToCloud(self):

objCalculator=Calculator()
result=objCalculator.add(10,8)

result=objCalculator.add(objCalculator,10,8)


objCalculator.invoice(result)














class FileManagement:

    def read(self):
        pass

    def process(self):
        print("I did some processing, now I want to write something")
        self.write()

    def write(self):
        pass

objFileManagement=FileManagement()
objFileManagement.read(objFileManagement)
objFileManagement.process()
objFileManagement.write()



