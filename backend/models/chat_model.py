from mongoengine import Document,StringField

class Chat(Document):
    text=StringField()