# Used to avoid un-necessary errors, prevents the typing errors.
# Pydantic is the most widely used data validation library for Python.

# pip install pydantic

from pydantic import BaseModel  # always import the BaseModel from pydantic

class User(BaseModel):
    id_1: int  # it's the data type
    name: str
    is_active: bool

input_data = {"id_1": 101, "name": "Girish", "is_active": 2}

user = User(**input_data)  # to un-pack the dictionary, if not used, it'll take it as a single input, instead of 3
print(user)

# O/p: id_1=101 name='Girish' is_active=True

input_data = {"id_1": "101", "name": "Girish", "is_active": True}  # Pydantic will try to convert the string into an integer if at all possible

# O/p: id_1=101 name='Girish' is_active=True

input_data = {"id_1": "101a", "name": "Girish", "is_active": True}  # Pydantic won't be able to convert the string into an integer

# O/p: Traceback (most recent call last):
#   File "main.py", line 10, in <module>
#     user = User(**input_data)  # to un-pack the dictionary
#            ^^^^^^^^^^^^^^^^^^
# pydantic_core._pydantic_core.ValidationError: 1 validation error for User
# id_1
#   Input should be a valid integer, unable to parse string as an integer [type=int_parsi
# ng, input_value='101a', input_type=str]
#     For further information visit https://errors.pydantic.dev/2.10/v/int_parsing

input_data = {"id_1": "101", "name": "Girish"}  # Pydantic requires all the fields to be addressed

# O/p: Traceback (most recent call last):
#   File "main.py", line 10, in <module>
#     user = User(**input_data)  # to un-pack the dictionary
#            ^^^^^^^^^^^^^^^^^^
# pydantic_core._pydantic_core.ValidationError: 1 validation error for User
# is_active
#   Field required [type=missing, input_value={'id_1': '101', 'name': 'Girish'}, input_ty
# pe=dict]
#     For further information visit https://errors.pydantic.dev/2.10/v/missing

# Using Pydantic and typing together
from pydantic import BaseModel
from typing import List, Dict, Optional

class User(BaseModel):
    user_id: int
    items: List[str]  # # Using List from typing and str from Pydantic
    quantities: Dict[str, int]

class Book(BaseModel):
    book_name: str
    book_image: Optional[str] = None  # If None is not given, an error will be thrown

input_data = {"user_id": 101, "items": ["Je", "Jeee"], "quantities": {"hello": 1}}

input_1 = {"book_name": "Hello"}

user = User(**input_data)
print(user)

book = Book(**input_1)
print(book)

# O/p:
# user_id=101 items=['Je', 'Jeee'] quantities={'hello': 1}
# book_name='Hello' book_image=None

# Use of field
from typing import Optional
from pydantic import BaseModel, Field

class Employee(BaseModel):
    id_1: int
    name: str = Field(
        ...,  # It means this field is required
        min_length = 0,
        max_length = 50,
        description = "Employee Name",
        example = "Girish Shetiya"
    )
    department: Optional[str] = "General"
    salary: float = Field(
        ...,
        ge = 10000  # greater than or equal to
    )

# field_validator
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    username: str
    
    @field_validator("username")
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be atleast 4 characters")
        return v

# model_validator
class SignupData(BaseModel):
    password: str
    confirm_password: str
    
    @model_validator(mode = "after")
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Passwords don't match")
        return values

# Computed property in pydantic
from pydantic import BaseModel, computed_field, Field

class Product(BaseModel):
    price: float
    quantity: int
    
    @computed_field
    @property
    def total_price(self) -> float:  # return type is necessary
        return self.price * self.quantity
    
class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(...,ge = 1)
    rate_per_night: float
    
    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night    

booking = Booking(
    user_id = 123,
    room_id = 456,
    nights = 2,
    rate_per_night = 200
)

print(booking.total_amount)  # 400.0

#Advance pydantic validators
from pydantic import BaseModel, field_validator, model_validator
from datetime import datetime

class Person(BaseModel):
    first_name: str
    last_name: str
    
    @field_validator("first_name", "last_name")  # multiple field validation
    def names_must_be_capitalize(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized.")
        return v


class Product(BaseModel):
    price: str
    
    @field_validator("price", mode="before")
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace("$", ""))
        return v
        
class DateRange(BaseModel):
    start_date: datetime
    end_date: datetime
    
    @model_validator(mode = "after")
    def validate_date_range(cls, v):
        if values.start_date >= values.end_date:
            raise ValueError("End date must be after the start date")
        return values


# Nested models in pydantic
from typing import List, Optional
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    postal_code: str
    
class User(BaseModel):
    id_1: int
    name: str
    address: Address

address = Address(
    street = "123",
    city = "Mumbai",
    postal_code = "123123",
)

user = User(
    id_1 = 1,
    name = "Girish",
    address = address
)

# The below could be used, but not necessary
# user_data = {
#     "id_1": 1,
#     "name": "Girish",
#     "address": {
#         "street": "123",
#         "city": "Mumbai",
#         "postal_code": "123123"
#     }
# }

print(user.name)  # Girish
print(user.address.postal_code)  # 123123


