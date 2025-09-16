import streamlit as st
import pandas as pd
import cv2
import numpy as np
import time
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# Set background image
def set_bg():
    bg_image = "background.jpg"
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: url("data:image/jpg;base64,{bg_image}") no-repeat center center fixed;
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg()

ts = time.time()
date = datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
timestamp = datetime.fromtimestamp(ts).strftime("%H:%M-%S")

count = st_autorefresh(interval=2000, limit=100, key="fizzbuzzcounter")

df = pd.read_csv("Attendance/Attendance_" + date + ".csv")

st.dataframe(df.style.highlight_max(axis=0))

# Open camera feed on right side
cap = cv2.VideoCapture(0)
stframe = st.empty()

while True:
    ret, frame = cap.read()
    if not ret:
        st.write("Failed to open camera")
        break
    
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = cv2.resize(frame, (300, 300))
    stframe.image(frame, caption="Camera Feed", use_column_width=False)

cap.release()
