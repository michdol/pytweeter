# What you will do

## What is a database

Build a mental model of what a database is. 

`A database is an organized collection of structured information, or data, typically stored electronically in a computer system.`

It allows users to store and retrieve data. When data is inserted, the record in the database is given `id`. Database manages values assigned to the `id` column.

## Types of databases

2 most common are **Relational Databases** (Postgresql) and NoSQL (Redis). 

SQL databases organize data into tables with columns - there is a defined schema.
NoSQL are schema-less - think like `dict` in Python. Key-value pairs stored in some kind of document.

# The task

At first you will create InMemoryDatabase using any data structures you like (`dict, list, set`, etc.).

The data stored in in-memory databases lives only as long as the **program** (running Python code) using it lives. When you shut down the program - the data is gone.

## How your database will be used

### In tests

At first you will work only on the InMemoryDatabase class. You will also write unit tests to make sure your code is correct.

Note: 

```python
# in_memory.py

class InMemoryDatabase(...):
	def create_user(self, username: str) -> User: ...
	def get_user(self, user_id: int) -> User: ...
	
	
# test_in_memory.py

def test_create_user():
	db = InMemoryDatabase()
	username = "Luci"
	user = db.create_user(username)
	
	assert isinstance(user.id, int)
	assert user.username == username
	
	second_user = db.create_user("Mika")
	assert isinstance(user.id, int)
	assert second_user.username == "Mika"
	assert second_user.id != user.id
```

Note: inside `tweeter/service/protocol.py` each method has a `docstring`. It describes behavior of the method. Your `InMemoryDatabase` class should implement `DatabaseProtocol`. If you're not sure what code to write, read the docstring.

```python
class DatabaseProtocol(Protocol):
    def create_user(self, username: str) -> User:
        """Creates a user with the given username.
        Assigns unique id: int to new users.

        Args:
            username: Unique name of the user.

        Returns:
            Newly created User domain object.

        Raises:
            UserAlreadyExists: If a user with the provided name already exists.
        """
        ...

```

### In services

When you're done with the class, you will be able to use that database inside `UserService` and `TweetService`.

Services are where **business logic** should live. Business logic is what the application is actually doing. When you post a tweet, the `TweetService` handles the validation (length of the tweet, allowed contents, etc.). I'll explain services more later.

```python

class UserService:
    """Service for creating, retrieving, updating, and deleting users."""

    def __init__(self, db: DatabaseProtocol):
        self.db = db

    def create_user(self, username: str) -> User:
        """ ... """
        # some code
        user = self.db.create_user(username=username)
        # some code
        return user


db = InMemoryDatabase()
user_service = UserService(db=db)
user = user_service.create_user("Luci")
```

You should also create tests for each service.

### In a HTTP server

Databases are used in HTTP servers to store data sent by users from the internet. We don't want to expose database directly in endpoints, so we **wrap** them in services `UserService(db=db)` and interact with the application via the services. Services perform validation necessary to keep the application and the data safe. Database only stores the data. Each class (component) has its responsibility. Good rule of thumb is to make 1 class be responsible for 1 thing.

```python
from fastapi import FastAPI, JSONResponse, status

app = FastAPI
db = InMemoryDatabase()
user_service = UserService(db=db)

@app.post("/users")
def create_user(username: str) -> dict:
	try:
		user = user_service.create_user(username)
		return JSONResponse(status_code=status.HTTP_201_CREATED, content)
	except TweeterError as e:
		return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"reason": "Data provided by user was wrong"})

```

That's all for now. There are more tasks later:
1. creating SQL database class and connecting to real Relational Database
2. using ORM library - just like the previous point but you will use production-ready database library and connect to the same database from the #1.
