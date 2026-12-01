# from fastapi import FastAPI

# app = FastAPI()

# Home route
# @app.get("/")
# def home():
#     return {"message":"welcome to fastapi"}

# aboutroute
# @app.get("/about")
# def about():
#     return {"message":"welcome to fastapi for about page"}


# # users route

# @app.get("/users")
# def users():
#     return {
#         "users": ["sonam","mohit"]
#     }



# Path paramter for dynamic routes
# @app.get("/users/{user_id}")
# def get_user(user_id):
#     return {"user_id": user_id}


# dynamic route based on the data = int
# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     return {"user_id": user_id}


# Lecture = query paramter
# @app.get("/users")
# def get_users(name: str = None):
#     return {"Name":name}


# multiple query paramter
# @app.get("/items")
# def get_users(name: str = None, price: int=0):
#     return {
#         "Name":name, 
#         "Price":price
#         }



# Lecture = Request Body POST

# @app.post("/create-user")
# def create_user(name:str, age:int):
#  return {
#     "name":name,
#     "age":age
# }


# @app.post("/create-user")
# def create_user(user:dict):
#  return {
#       "message": "user created",
#       "data": user
# }

# PYdantic

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class User(BaseModel):
#     name:str
#     age:int

# @app.post("create_user")
# def create_user(user:User):
#  return {
#       "message": "user created",
#       "data": user   
#  }



# LECTURE= PYDANTIC MODEL

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
#     email:str

# @app.post("/create_user")
# def create_user(user:User):
#  return {
#       "message": "user created",
#       "data": user   
#  }


# NESTED MODELS

class Address(BaseModel):
    pincode:int


class User(BaseModel):
        name:str
        age:int
        address:Address

@app.post("/create_user")
def create_user(user:User):
        return user  

