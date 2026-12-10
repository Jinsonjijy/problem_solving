"""
just implementing a class =>student and generating a lot of student objects of that class and using that later
"""
class member:
    def __init__(self,age):
        self.age=age

    def checking_age(self):
        if self.age>18:
            print("he is eligible")
        else:
            print("he is not eligible")
class faculty:
    def __init__(self,name,dept):
        self.name=name
        self.dept=dept
    def printing_faculty_details(self):
        print(f"{self.name} {self.dept}")

class student(member,faculty):
    def __init__(self,name,age,roll,phone_number,faculty_name,dept):
        self.name=name
        self.age=age
        self.roll=roll
        self.phone_number=phone_number
        super().__init__(age)

    def printing_all_details(self):
        print(f"name :{self.name}\n roll number :{self.roll}\n age :{self.age}\n phone number:{self.phone_number}")
if __name__=="__main__":
    n=int(input("enter the number of students:"))
    list=[]
    for i in range(n):
        name=input("enter the name")
        age=int(input("enter the age"))
        roll=int(input("enter the roll number"))
        phone_number=int(input("enter the phone_number"))
        i=student(name,age,roll,phone_number)
        list.append(i)

    list[0].printing_all_details()
    list[0].checking_age()
