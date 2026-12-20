import streamlit as st

st.write('hello world')
st.title('this is title')
st.header('this is header')
st.subheader('this is ssubheader')

st.button('click me')

st.checkbox('checkk')

st.slider("select level",1,5,8)

uploadfile=st.file_uploader("upload a file",type=["xls","xlsx"])
if(uploadfile):
    df = pd.read_xls(uploadfile)
