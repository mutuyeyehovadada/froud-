import streamlit as st
import pickle
import numpy as np

try:
    with open('25RP18466.pkl','rb') as file:
        Model=pickle.load(file)
    print("Model  yes loaded Well")
    
    st.title("👨‍🎓👩‍🎓Student Job placement")
    st.write("Fill the following information, to make prediction")
    
    Acad=st.number_input("Academic performance")
    comm=st.number_input("Communication skills")
    Extr=st.number_input("Extra_Curricular_score")
    iq=st.number_input("IQ")
    intern=st.selectbox("Internship Experience",["Yes","No"])
    sem=st.number_input("Previous marks")
    Proj=st.number_input("Project conducted")
    
    value=0
    if intern == "Yes":
        value=1
    if intern == "No":
        value=0
        
    if st.button("Predict"):
        Input_data=np.array([[Acad,comm,Extr,iq,value,sem,Proj]])
        pred=Model.predict(Input_data)
        
        if pred[0]==1:
            st.success("👍 Student will be Placed")
            
        if pred[0]==0:
            st.success("👎 Student will not be Placed")
            
            
except:
    print("Model not loaded Well")
    