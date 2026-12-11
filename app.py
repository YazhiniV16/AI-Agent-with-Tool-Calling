
import streamlit as st

from agent.agent import run_agent
from agent.tool_registry import AVAILABLE_FUNCTIONS


st.set_page_config(
    page_title="AI Agent Assistant",
    page_icon="🤖",
    layout="wide"
)


# Sidebar
with st.sidebar:

    st.title("🤖 AI Agent")

    st.write("An AI assistant powered by Ollama.")

    st.divider()

    st.subheader("Available Tools")

    for tool_name in AVAILABLE_FUNCTIONS:
        st.write("🛠️", tool_name)

    st.divider()

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.rerun()


# Main page
st.title("AI Agent with Tool Calling")

st.caption(
    "Ask questions and let the agent select the appropriate tools."
)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_question = st.chat_input("Ask your AI agent...")


if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        tool_activity = []

        def show_tool_activity(name, details, status):

            tool_activity.append({
                "name": name,
                "details": details,
                "status": status
            })

        with st.spinner("AI Agent is thinking..."):

            answer = run_agent(
                user_question,
                st.session_state.chat_history,
                tool_callback=show_tool_activity
            )

        # Display tool activity
        if tool_activity:

            with st.expander("View Tool Execution"):

                for activity in tool_activity:

                    st.write(
                        f"🛠️ {activity['name']} - "
                        f"{activity['status']}"
                    )

                    st.json(activity["details"])

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
