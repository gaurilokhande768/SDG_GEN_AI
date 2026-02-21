import streamlit as st
import pandas as pd
import numpy as np

#Displaying text content 
st.title("My First STREAMLIT App")
st.write("Hello Gauri!")
st.text("Lets Start")

#Creating charts using Pandas & numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

#Sidebar, Imae & vedio
st.sidebar.title("Navigation")
st.image("https://npr.brightspotcdn.com/dims3/default/strip/false/crop/5820x3880+0+0/resize/1100/quality/50/format/jpeg/?url=http%3A%2F%2Fnpr-brightspot.s3.amazonaws.com%2F72%2Ffc%2F0eded95242928b10a7347c74e7dc%2Fap26049802863613.jpg", caption="A picture of Icehockey players")
st.video("https://youtu.be/Wq7QTNEivII")

#File upload(csv)
upload_file = st.file_uploader("Upload a CSV File", type='csv')
if(upload_file):
   df=pd.read_csv(upload_file)
   st.dataframe(df)

#Taking user input
name=st.text_input("Enter your Name : ")
if st.button("Welcome"):
   st.success(f"Hello, {name}")

#Text and markdown formatting
st.header("This is a Header")
st.subheader("This is a Subheader")
st.markdown("**Bold**,*Italic*,'Code',[Link](https://streamlit.io/)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What is your Name?")
st.text_area("Write something....")
st.number_input("Pick a number", min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("Select a fruit",["Apple","Banana","Mango"])
st.multiselect("Choose Toppings",["Cheese","Tomato","Olives"])
st.radio("Pick one",["Option A","Option B"])
st.checkbox("I agree to the terms")

#Matplotlib Integration
import matplotlib.pyplot as plt
fig, ax=plt.subplots()
ax.plot([2,3,4],[4,5,6])
st.pyplot(fig)
