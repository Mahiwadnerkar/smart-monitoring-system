import streamlit as st
import requests
import time

st.set_page_config(page_title="Smart Monitoring Dashboard", layout="centered")

st.title("Smart Monitoring Dashboard")

placeholder = st.empty()

while True:

    response = requests.get("http://localhost:8000/status")

    data = response.json()

    temperature = data["temperature"]

    if temperature > 70:
        status = "HIGH ALERT"
        color = "red"

    elif temperature < 50:
        status = "LOW"
        color = "blue"

    else:
        status = "NORMAL"
        color = "green"

    placeholder.markdown(
        f"""
        <div style="
            background-color:#1e1e1e;
            padding:30px;
            border-radius:20px;
            text-align:center;
            color:white;
            box-shadow:0px 0px 20px gray;
        ">
            <h1>{temperature} °C</h1>
		<div style="
    			color:{color};
    			font-size:40px;
    			font-weight:bold;
    			margin-top:20px;
	">
    	{status}
</div>

                    """,
        unsafe_allow_html=True
    )

    time.sleep(2)