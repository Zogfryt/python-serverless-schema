import streamlit as st
import requests

response = requests.get('http://backend:8000/')
respones = response.json()

st.write(response.get('message','No response from backend'))

