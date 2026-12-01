# import customjson
# import custommmath

# customjson.load("abc.txt")
# customjson.dump("aaa", "abc.txt")
# print(custommmath.add(2, 3))
from fastapi import FastAPI, HTTPException
from http.client import HTTPException
from user import User

from fastapi import FastAPI

app = FastAPI()

usersinfo = [User(userid=1, username="joy", address="hyd"),
             User(userid=2, username="hari", address="bang"),
             User(userid=3, username="venu", address="chennai")]


productsinfo = [
    {"productid": 1, "productname": "laptop", "image": "laptopimage"}]


@app.get("/")
def greet():
    return "welcome to fastapi"


@app.get("/users")
def getusers():
    # get data from database
    return usersinfo


@app.get("/users/{userid}")
def getuserbyid(userid: int):
    try:
        for item in usersinfo:
            if item.userid == userid:
                return item
    except Exception as e:
        return HTTPException(
            500,
            f"{type(e).__name__}: {e}"
        )


@app.post("/users")
def insertuser(user: User):
    # insert database data
    usersinfo.append(user)
    return usersinfo


@app.put("/users")
def updateuser(user: User):
    # update user info into database
    for item in usersinfo:
        if item.userid == user.userid:
            item.address = user.address
            item.username = user.username
    return usersinfo


@app.delete("/users")
def deleteuser(user: User):
    # delete user from database
    usersinfo.remove(user)
    return usersinfo

@app.post("/dataingestion")
def dataingestion(fileupload):
    # load document
    # chunking 
    # emebdding
    # store into vectordb
    return "ingestion successfull"


@app.get("/chat/{query}")
def dataingestion(query):
    # convert quyery into embedding
    # simantic search
    # build prompt
    # send prompt llm
    # llm generate answer
    return "answer"

