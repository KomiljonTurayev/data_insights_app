import streamlit as st
import requests
import json

# Function to make the POST request
def send_message_to_api(message, conversation_id=None):
    url = "http://localhost:2000/api/v1/chat/"
    headers = {"Content-Type": "application/json"}
    data = {
        "message": message,
        "conversation_id": conversation_id
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        if response.status_code == 200:
            return response.json()  # Assuming the response is in JSON format
        else:
            return f"Error: {response.status_code}, {response.text}"
    except Exception as e:
        return f"Error: {str(e)}"

# Streamlit UI
st.title("Chat with Python API")
st.write("Enter a message and receive a response from the API.")

# Input for the user message
message = st.text_input("Enter your message:", "Tell me about Python programming")

# Optional input for conversation ID
conversation_id = st.text_input("Conversation ID (optional):")

# When the user presses the button
if st.button("Send Message"):
    # Call the API function
    response = send_message_to_api(message, conversation_id)
    
    # Display the response
    st.write("Response from API:")
    st.json(response)  # This will display the response as JSON

