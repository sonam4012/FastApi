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

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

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

# class Address(BaseModel):
#     pincode:int


# class User(BaseModel):
#         name:str
#         age:int
#         address:Address

# @app.post("/create_user")
# def create_user(user:User):
#         return user  




# LECTURE= TODO PROJECT

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# todos = []

# class Todo(BaseModel):
#     id:int
#     title:str
#     completed:bool

# @app.post("/todos")
# def create_todo(todo:Todo):
#     todos.append(todo)
#     return{
#         "message":"Todo added",
#         "data":todo
#     }

# @app.get("/todos")
# def get_todo():
#     return todos


   #if we want single data, we use path params

# @app.get("/todos/{todo_id}")
# def get_todo(todo_id:int):
#      for todo in todos:
#         if todo.id == todo_id:
#             return todo
#      return{"error":"todo not found"}   



     #update the api
# @app.put("/todos/{todo_id}")
# def update_todo(todo_id:int,update_todo:Todo):
#         for index,todo in enumerate(todos):
#             if todo.id == todo_id:
#                 todos[index] = update_todo
#                 return {
#                     "message":"Data Updates",
#                     "data":updated_todo
#                 }  
#         return {"error":"todo not found"} 



        # delete the api based on id
# @app. delete("/todos/{todo_id}")
# def delete_todo(todo_id:int):
#         for index, todo in enumerate(todos):
#             if todo.id == todo_id:
#                 todos.pop(index)
#                 return {"message":"data deleted"}   





#LECTURE REAL WORLD API = PATH PARAMS + QUERY PARAMS + BODY COMBO

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# users= []

# class User(BaseModel):
#     name:str
#     age:int


# @app.post("/users")
# def create_user(user:User):
#  users.append(user)
#  return{
#     "message":"User Created",
#     "data":user
#  }

# @app.put("/users/{user_id}")
# def updated_user(user_id:int,user:User,notify:bool = False):
    # if user_id < len(users):
    #     users[user_id] = user
    #     return{
    #         "message":"user updated",
    #         "notify":notify,
    #         "data":user
    #     }

    # return {
    #     "error":"user not found"
    #  }



# Lecture : Response Modals

# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
#     password:str

# class UserResponse(BaseModel):
#     name:str
#     age:int


# @app.get("/user", response_model= UserResponse) 
# def get_user():
#     return{
#         "name":"Mohit",
#         "age":24,
#         "passwords":"123456"
#     }  




# LECTURE = STATUS CODE AND RESPONSE

# from fastapi import FastAPI, status,HTTPException

# app = FastAPI()

# @app.post("/create_user",status_code=status.HTTP_201_CREATED)
# def create_user():
#     return{
#         "message":"User Created"
    # }

 #custome response= ac to me


# @app.get("/user")
# def get_user():
#     return{
#         "status":"Success",
#         "message":"User Fetched",
#         "data":{
#             "name":"Mohit",
#             "age":24
#         }
#     }


    #error handling

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id != 1:
#         raise HTTPException(
#          status_code=404,
#          details="User not found"
#         )
            
#     return {
#     "id":1,
#     "name":"Mohit"
#      }




#lecture - exceptio handling


# from fastapi import FastAPI, HTTPException

# app = FastAPI()

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id !=1:
#         raise HTTPException(
#             status_code = 404,
#             details= "User NOt Found"
#         )
#     return{
#         "id":1,
#         "name":"Mohit"
#         }



#lecture = dependcy injection

from fastapi import FastAPI, Depends,Header,HTTPException

app = FastAPI()

# def common_logic():
#     return { 
#         "message":"Common Logic executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#         return data


 # example of resulable code

# def get_current_user():
#     return {
#         "user":"Mohit"
#     } 

# @app.get("/profile")
# def profile(user = Depends(get_current_user)):
#     return user  

# @app.get("/dashboard")
# def dashboard(user = Depends(get_current_user)):
#     return user  


# THROUGH AUTH HOW TO HANLDE THE TOKEN BY DEPENDCY INJECTION


def varify_token(token: str = Header(None)):
    if token != "mysecrettoken":
       raise HTTPException(
        status_code=401,
        detail="Unauthorized"
    )
    return {
        "user": "Authorized User"
    }


@app.get("/secure-data")
def secure_data(user = Depends(varify_token)):
        return {
            "message":"Secure data accessed",
            "user":user
        }



