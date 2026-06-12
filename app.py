import streamlit as st

def chatbot_response(query):
    query = query.lower()
    if "admission" in query:
        return "Admissions are open at AUST."
    elif "fee" in query:
        return "Fee structure is available on the AUST website."
    elif "hostel" in query:
        return "Hostel facility is available for AUST students."
    elif "library" in query:
        return "AUST Library is open from 8 AM to 8 PM."
    elif "scholarship" in query:
        return "Scholarships are available for deserving students at AUST."
    elif "timetable" in query:
        return "Timetable is available from the department office."
    elif "name" in query:
        return "The university name is Abbottabad University of Science and Technology (AUST)."
    elif "aust" in query:
        return "AUST stands for Abbottabad University of Science and Technology."
    elif "open" in query or "established" in query:
        return "AUST was established in 2015."
    elif "vice chancellor" in query:
        return "Please visit the official AUST website for the latest Vice Chancellor information."
    elif "location" in query or "where" in query:
        return "AUST is located in Havelian, Abbottabad, Khyber Pakhtunkhwa, Pakistan."
    elif "contact" in query:
        return "You can contact AUST through its official website or administration office."
    else:
        return "Sorry, I don't understand your question."

st.title("AUST Chatbot")
user_input = st.text_input("Ask me about AUST:")
if user_input:
    st.write("**Answer:**", chatbot_response(user_input))
