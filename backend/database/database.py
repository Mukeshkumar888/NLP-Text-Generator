from mongoengine import connect
def db_connect():
    try:
        connect(host='mongodb://localhost:27017/search-engine')
        print("db connected✅")
    except:
        print("db connection failed ❌")
    