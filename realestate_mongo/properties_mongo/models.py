from mongoengine import Document, StringField, IntField, ReferenceField

class Agent(Document):
    name = StringField(required=True)
    phone = StringField(required=True)
    email = StringField(required=True)


class Property(Document):
    title = StringField(required=True)
    price = IntField(required=True)
    address = StringField(required=True)
    description = StringField()
    agent = ReferenceField(Agent)
