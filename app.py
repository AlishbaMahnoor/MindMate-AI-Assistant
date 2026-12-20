    st.session_state.pending_question = ""
    question = question.strip()
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            if looks_like_crisis(question):
                answer = (
                    "I'm sorry things feel so difficult. Your safety matters. If you may act on thoughts "
                    "of harming yourself or someone else, contact local emergency services now or go to "
                    "the nearest emergency department. If possible, tell a trusted person and ask them "
                    "to stay with you while you get help."
                )
                st.warning("This may be an urgent safety concern.")
                st.markdown(answer)
            elif not api_key:
                answer = "Please enter your Groq API key in the sidebar or add it to Streamlit Secrets."
                st.error(answer)
            else:
                try:
                    with st.spinner("MindMate is preparing a response..."):
                        answer = ask_groq(question, api_key, st.session_state.model_name, st.session_state.vector_store)
                    st.markdown(answer)
                    speak_text(answer)
                except Exception as error:
                    answer = "I could not get a response from Groq. Check your API key and model ID. Details: " + str(error)
                    st.error(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
            st.caption("AI-generated educational support • Not a diagnosis")

st.markdown("---")
st.caption("MindMate AI • Hackathon demonstration • No database or persistent storage")
