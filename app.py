import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# --- Step 1: Load API Key ---
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("🔴 API Key not found! Please set the GOOGLE_API_KEY in your .env file.")
    st.stop() # Stop the app if the key is not configured

# Configure the Google Generative AI client
genai.configure(api_key=api_key)

# --- Step 2: Initialize the Model ---
model = genai.GenerativeModel('gemini-1.5-flash')

# --- Step 3: Set up the Streamlit UI and Logic ---
st.title("My AI Chatbot 🤖")

user_input = st.text_input("What's on your mind?")

if st.button("Get Answer"):
    # Check if the user has provided input
    if user_input:
        try:
            # Call the model to generate content
            response = model.generate_content(user_input)
            # Display the response from the model
            st.markdown(response.text)
        except Exception as e:
            # Display a user-friendly error message if the API call fails
            st.error(f"An error occurred: {e}")
            st.info("This could be due to network issues, an invalid API key, or safety filters.")
    else:
        # Show a warning if the user clicks the button without any input
        st.warning("Please enter a question first!")


