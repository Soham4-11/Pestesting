import streamlit as st
import pickle
import numpy as np

st.title("check the environment")

carbon_emmision=st.number_input("carbon emmision amount:",min_value=0.0, format="%f")
energy_output=st.number_input("Energy Output:",min_value=0.0, format="%f")
renewability_index=st.number_input("renewability index:",min_value=0.0, format="%f")
cost_effieciency=st.number_input("cost effieciency:",min_value=0.0, format="%f")

with open('susmodel.pkl','rb') as file:
    model=pickle.load(file)

if st.button("predict"):
    input_data=np.array([[carbon_emmision,energy_output,renewability_index,cost_effieciency]])
    prediction=model.predict(input_data)

    if prediction[0]==1:
        st.success("congrats, environment is sustainable")
    else:
        st.info("it is not sustainable")
        