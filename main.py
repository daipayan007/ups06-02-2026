# # from agentic import ask_agent

# # def main():
# #     print("CSV Chatbot (offline)")
# #     print("Type 'exit' to quit\n")

# #     while True:
# #         user_input = input("You: ")

# #         if user_input.lower() == "exit":
# #             print("Exiting chatbot...")
# #             break

# #         answer = ask_agent(user_input)
# #         print("\nBot:", answer, "\n")


# # if __name__ == "__main__":
# #     main()

# import streamlit as st
# from agentic import ask_agent

# def main():
#     st.set_page_config(page_title="CSV Chatbot", page_icon="🤖")
#     st.title("CSV Chatbot")
#     st.write("Type your query below and get a response from the chatbot.")

#     # Keep chat history
#     if "messages" not in st.session_state:
#         st.session_state["messages"] = []

#     # Input box
#     user_input = st.text_input("You:", key="input")

#     if user_input:
#         if user_input.lower() == "exit":
#             st.write("Exiting chatbot...")
#         else:
#             # Call your agent
#             answer = ask_agent(user_input)

#             # Save to history
#             st.session_state["messages"].append(("You", user_input))
#             st.session_state["messages"].append(("Bot", answer))

#             # Clear input box after submission
#             st.session_state["input"] = ""

#     # Display chat history
#     for role, msg in st.session_state["messages"]:
#         if role == "You":
#             st.markdown(f"**You:** {msg}")
#         else:
#             st.markdown(f"**Bot:** {msg}")

# if __name__ == "__main__":
#     main()

# 

import streamlit as st
from agentic import ask_agent

st.set_page_config(page_title="CSV Chatbot", page_icon="🤖")
st.title("CSV Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("You:")
    submitted = st.form_submit_button("Ask")

if submitted and user_input.strip():
    with st.spinner("Thinking..."):
        answer = ask_agent(user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Bot", answer))

# Display chat history
for role, msg in st.session_state.messages:
    if role == "You":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**Bot:** {msg}")
