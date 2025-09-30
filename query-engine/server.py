import streamlit as st
import requests as req

st.title("A mini search engine")

if "upload_clicked" not in st.session_state:
    st.session_state.upload_clicked = False

click_upload = st.button("upload data")
if click_upload:
    st.session_state.upload_clicked = True  

if st.session_state.upload_clicked:
    chat_text = st.text_area("Feedback")
    chat_upload_button = st.button("save data")
    
    if chat_upload_button:
        final_data={"text":chat_text}
        response=req.post('http://127.0.0.1:5000/query-text',json=final_data)
        if response:
            st.text("data saved")
        else:
            st.text("failed storing")
            
            

user_question=st.text_input("what can i help you?")
click_to_answer=st.button("ASK")

if click_to_answer:
    final_question={"text":user_question}
    response=req.post('http://127.0.0.1:5000/query-answer',json=final_question)
    if response:
        result=response.json()
        for i,j in enumerate(result["data"]):
            st.text(i+1)
            st.text(j)
    else:
        st.text("failed server busy try again")
    
