
import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection

url = "https://docs.google.com/spreadsheets/d/1QVseEePT2Kh1i2IPgdS4v-phE7qwRh_9c98fJHz5jik/edit?gid=0#gid=0"

conn = st.connection("gsheets", type=GSheetsConnection)

st.title('STUDENT SURVEY')
st.header('AI usage in students school life')
st.write("sans smir ok!")

question1 = st.radio(
    "**Do you use AI for school?**",
    ["Yes", "No"]
)

question2 = None
question3 = None
question4 = None

if question1 == "Yes":
    st.write("Great!")

    question2 = st.radio(
        "**How much do you use AI in school?**",
        ["A lot", "Not very often", "Almost never", "Never"]
    )

    st.write("noted")

    question3 = st.radio(
        "**Do you understand the concepts or simply copy the answers?**",
        ["Understand the concepts", "Simply copying the answers"]
    )

    st.write("got it")

    question4 = st.radio(
        "**Do you trust AI?**",
        ["Yes", "No"]
    )

    st.write("GOT IT!")

elif question1 == "No":
    st.write("That's fine!")

question5 = st.radio(
    "**Do you study a lot outside of school (be honest)?**",
    ["Yes", "No"]
)

if question5 == "No":
    st.write("That is fine")
else:
    st.write("Fantastic!")

question6 = st.number_input(
    "**How many hours do you study?**",
    min_value=0,
    step=1
)

if question6 == 0:
    st.write("No study hours recorded.")
else:
    st.write("Noted!")

if st.button("Submit my answers"):

    new_response = {
        "AI usage": question1,
        "Frequency of AI usage": question2 or "N/A",
        "Main purpose": question3 or "N/A",
        "Trust in AI": question4 or "N/A",
        "Study habits": question5,
        "Daily study hours": question6
    }

    try:
        data = conn.read(
            spreadsheet=url,
            worksheet="Sheet1",
            ttl=0
        )

        updated_data = pd.concat(
            [data, pd.DataFrame([new_response])],
            ignore_index=True
        )

        conn.update(
            spreadsheet=url,
            worksheet="Sheet1",
            data=updated_data
        )

        st.success("Thank you for participating!")
        st.write("Your answers have been submitted.")

    except Exception as e:
        st.error(f"Could not save your answers: {e}")