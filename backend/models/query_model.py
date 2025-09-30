from mongoengine import Document,StringField

class Query(Document):
    text=StringField()