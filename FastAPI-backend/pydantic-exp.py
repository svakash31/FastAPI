from pydantic import BaseModel, EmailStr

class Person(BaseModel):
    name: str
    age : int
    email : EmailStr

value = Person(name="Akash",age=23,email="aks@gmail.com")
print(value)