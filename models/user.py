from datetime import datetime
from mongoengine import Document
from mongoengine.fields import (DateTimeField, StringField, BooleanField, EmailField, IntField)

'''
    # User MongoDB Model
'''


class User(Document):
    meta = {'collection': 'users', 'strict': False}
    name = StringField()
    email = EmailField(unique=True, required=True)
    password = StringField(required=True)
    marketing = BooleanField(default=False)
    createDate = DateTimeField(default=datetime.now())
    role = StringField(default="BASIC")
    authenticated = BooleanField(default=False)