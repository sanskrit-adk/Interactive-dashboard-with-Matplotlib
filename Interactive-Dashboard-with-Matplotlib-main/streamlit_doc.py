import streamlit as st
import time

st.title('startup Dashboard')
st.header('I am learning Streamlit')
st.subheader('Suman Lama')

st.write('This is a normal text')

st.markdown("""
### My favorite movies
- Race 3
- houseful
""")

st.metric('revenue','Rs 3L','-3%')

st.sidebar.title('sidebar title')

col1, col2 = st.columns(2)

with col1:
    st.title('Suman lama 1st')

with col2:
    st.title('Suman Lama 2nd')

st.error('Login Failed')

st.success('Login Successful')

bar=st.progress(0)

for i in range(1,101):
    time.sleep(0.1)
    bar.progress(i)

st.text_input('enter a text')
st.time_input('enetr a data')
st.date_input('enter a date')

email=st.text_input('enter a email')
password=st.text_input('enter a password')
gender=st.selectbox('select gender',['male', 'female'])

btn=st.button('Login')

if btn:
    if email=='Suman@gmail.com' and password=='1234':
        st.success('Login successfull')
        st.balloons()
        st.write(gender)
    else:
        st.error('Login failed')

file=st.file_uploader('upload csv')
if file is not None:
    df=pd.read_csv(file)
    st.dataframe(df.describe())
