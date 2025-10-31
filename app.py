import streamlit as st
from google import genai
import os

# Set up the Gemini API key
# For local development, you can set this as an environment variable.
# For Streamlit Cloud, add it to your app's secrets.
if "GEMINI_API_KEY" in st.secrets:
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
else:
    st.warning("Gemini API key not found. Please add it to your Streamlit secrets.", icon="⚠️")

# Initialize the Gemini client if the API key is available
try:
    client = genai.Client()
except (AttributeError, AssertionError) as e:
    st.error("Failed to initialize Gemini client. Please check your API key.")
    client = None

# Application Title
st.title("A2A Agent with Gemini API")

# --- Agent Discovery ---
st.subheader("Discover Available A2A Agents")
# In a real-world scenario, this information would be fetched from an agent discovery service.
# For this demo, we are using a static list.
available_agents = {
    "Gemini 2.5 Flash": "A powerful and fast multimodal model for a variety of generative AI tasks[13][16].",
    "Adobe A2A Agent": "An agent for streamlining creative workflows and content creation[13].",
    "ServiceNow AI Agent Fabric": "Connects various agents to improve enterprise workflow automation[13].",
    "S&P Global Market Intelligence Agent": "Provides financial information and market data insights[13]."
}
for agent, description in available_agents.items():
    st.markdown(f"- **{agent}**: {description}")

# --- Knowledge Base ---
st.subheader("Knowledge Base: Data Science")
kb_content = {
    "Definition": "Data Science is an interdisciplinary field that uses scientific methods, processes, algorithms, and systems to extract knowledge and insights from structured and unstructured data[22].",
    "Key Concepts": "Includes topics like machine learning, statistical analysis, data visualization, and big data technologies[18].",
    "Common Tools": "Popular libraries and tools include Python (with pandas, NumPy, scikit-learn), R, SQL, and platforms like Jupyter Notebooks and Apache Spark[18]."
}

for topic, content in kb_content.items():
    st.markdown(f"**{topic}**: {content}")


# --- Chat Interface ---
st.subheader("Chat with the Gemini Agent")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What would you like to ask?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display agent response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        if client:
            try:
                # Generate content using the Gemini model
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                if response and response.text:
                    full_response = response.text
                else:
                    full_response = "I'm sorry, I couldn't generate a response."
            except Exception as e:
                full_response = f"An error occurred: {e}"
        else:
            full_response = "Gemini client is not configured. Please check your API key."

        message_placeholder.markdown(full_response)
    # Add agent response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})

