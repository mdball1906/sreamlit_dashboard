import streamlit as st
from datetime import datetime, time

st.header('Test Slider')
age = st.slider('How old are you?', 0, 130, 25)
st.write(age)

st.subheader('Test Time Input')
values = st.slider('Selct a range of values', 0.0, 100.0, (25.0, 75.0))
st.write('Values:', values)

st.subheader('Test Time Input')
appointment = st.slider('Schedule your appointment:', value=(time(11, 30), time(12, 45)))
st.write('Appointment:', appointment)
