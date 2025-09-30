from flask import Flask,jsonify,request
from database.database import db_connect
from models.chat_model import Chat
from models.query_model import Query
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
app=Flask(__name__)
db_connect()

@app.route('/',methods=["GET"])
def home():
    return jsonify({"message":"this is home route"})


@app.route('/query-text',methods=["POST"])
def query_text():
    try:
        data=request.get_json()
        if data:
            response=Query(text=data["text"]).save()
            if response:
                return jsonify({"message":"text stored in data base"}) 
            else:
                return jsonify({"message":"storing is failed"}) 
        else:
            return jsonify({"message":"data is missing"})
    except:
        return jsonify({"message":"internal server error"})
    
    
    
@app.route('/chat-text',methods=["POST"])
def chat_text():
    try:
        data=request.get_json()
        if data:
            response=Chat(text=data["text"]).save()
            if response:
                return jsonify({"message":"chat text stored"})
            else:
                return jsonify({"message":"storing is failed"})
        else:
            return jsonify({"message":"data is missing"})
    except:
        return jsonify({"message":"internal server error"})
        


@app.route('/chat-answer',methods=["POST"])
def give_chat_answer():
    question=request.get_json()
    query=question["question"]
    data=Chat.objects()
    documents=[]
    for i in data:
        documents.append(i["text"])
        
    vectorize=TfidfVectorizer()
    document_matrix=vectorize.fit_transform(documents)
    query_matrix=vectorize.transform([query])
    similarity=cosine_similarity(query_matrix,document_matrix)
    best_match_id=similarity.argmax()
    best_answer=documents[best_match_id]
    
    return jsonify({"message":"question received","answer":best_answer})   


@app.route('/query-answer',methods=["POST"])
def query_chat_answer():
    question=request.get_json()
    if question:
        data=Query.objects()
        documents=[]
        for i in data:
            documents.append(i["text"])
            
        vectorize=TfidfVectorizer()
        document_matrix=vectorize.fit_transform(documents)
        query_matrix=vectorize.transform([question["text"]])
        similarity=cosine_similarity(query_matrix,document_matrix)
        rankings=np.argsort(similarity[0])[::-1]
        final_answers=[]
        for i in rankings:
            final_answers.append(documents[i])
        return jsonify({"message":"received question","data":final_answers})
    else:
        return jsonify({"message":"question is missing"})
app.run(debug=True)