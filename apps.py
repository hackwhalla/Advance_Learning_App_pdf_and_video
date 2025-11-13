#streamlit run apps.py
#pip freeze > requirements.txt
#pip install -r requirements.txt



import streamlit as st
import time
import os
import RAG_chatbot as rg
import chat_with_video as cwv
import video_chatbot as vc

st.set_page_config(page_title="Multi-Chat Bot", layout="wide")

# ---- HOME PAGE ----
if 'page' not in st.session_state:
    st.session_state.page = "home"

if st.session_state.page == "home":
    st.title("📚 Multi-Modal Chat Bot ( Talk with PDF's and VIDEO)")
    st.write("Choose the mode to chat with your documents or videos:")

    option = st.radio("Select mode:", ("Chat with PDF", "Chat with Video"))

    if option == "Chat with PDF":
        pdf_file = st.file_uploader("Upload your PDF", type=["pdf"])
        if pdf_file:
            pdf_path = os.path.join("temp", pdf_file.name)
            os.makedirs("temp", exist_ok=True)
            with open(pdf_path, "wb") as f:
                f.write(pdf_file.getbuffer())

            llm, embedding, vectorstore = rg.load(pdf_path)
            st.session_state.page = "pdf_chat"
            st.session_state.vectorstore = vectorstore
            st.session_state.llm = llm
            st.session_state.pdf_path = pdf_path
            st.rerun()

    elif option == "Chat with Video":
        video_file = st.file_uploader("Upload your MP4 video", type=["mp4"])
        if video_file:
            video_path = os.path.join("temp", video_file.name)
            os.makedirs("video", exist_ok=True)
            with open(video_path, "wb") as f:
                f.write(video_file.getbuffer())
            print(video_path)
            # Run backend preprocessing
            video_files = video_path
            audio_file = cwv.extract_audio(video_files)
            time.sleep(1)
            segments = cwv.transcribe_audio_with_timestamps(audio_file)
            time.sleep(1)
            combined = cwv.combine_segments(segments)
            segments_list = cwv.single_segment_to_list(combined)
            frames, times = cwv.extract_keyframes(video_files, output_dir="extracted_keyframes")
            notes = cwv.call_gemini_multimodal("extracted_keyframes",segments_list)
            clean_notes = cwv.clean_text(notes)

            # Delete temp folders after processing
            cwv.delete_path("extracted_keyframes", video_files, audio_file)

            st.session_state.page = "video_chat"
            st.session_state.video_notes = clean_notes
            st.rerun()


# ---- PDF Chat Page ----
elif st.session_state.page == "pdf_chat":
    st.title("💬 PDF Chat Bot")
    vectorstore = st.session_state.vectorstore
    llm = st.session_state.llm

    # Initialize chat history
    if "chat_history_pdf" not in st.session_state:
        st.session_state.chat_history_pdf = []

    # Display all previous messages
    st.subheader("Chat History:")
    for chat in st.session_state.chat_history_pdf:
        st.markdown(f"🧑‍💻 **You:** {chat['user']}")
        st.markdown(f"🤖 **Bot:** {chat['bot']}")
        st.divider()

    query = st.text_input("Enter your query:")

    if st.button("Send"):
        if query.strip():
            only_texts = rg.similarity_search(vectorstore, query)
            result = rg.query_llm(only_texts, query, llm)

            # Store new message in history
            st.session_state.chat_history_pdf.append({"user": query, "bot": result})
            st.rerun()
            

    # Option to clear chat
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history_pdf = []
        st.rerun()

    if st.button("🏠 Go Home"):
        st.session_state.page = "home"
        st.rerun()


# ---- Video Chat Page ----
elif st.session_state.page == "video_chat":
    st.title("🎥 Video Chat Bot with Notes")

    col1, col2 = st.columns([1, 1])

    # Notes section
    with col1:
        st.subheader("📝 Video Notes (Editable)")
        notes = st.text_area("Your notes:", value=st.session_state.video_notes, height=500)

        # Download button
        st.download_button(
            label="⬇️ Download Notes",
            data=notes,
            file_name="Video_Notes.txt",
            mime="text/plain"
        )

        if st.button("🏠 Go Home"):
            st.session_state.page = "home"
            st.rerun()

    # Chat section
    with col2:
        st.subheader("💬 Chat with Video Content")
        llm = vc.load()

        # Initialize chat history
        if "chat_history_video" not in st.session_state:
            st.session_state.chat_history_video = []

        # Show previous messages
        for chat in st.session_state.chat_history_video:
            st.markdown(f"🧑‍💻 **You:** {chat['user']}")
            st.markdown(f"🤖 **Bot:** {chat['bot']}")
            st.divider()

        query = st.text_input("Ask a question in the video content:")

        if st.button("Send", key="video_chat_btn"):
            if query.strip():
                #llm = vc.load()
                response = vc.query_llm(query, st.session_state.video_notes,llm)
                st.session_state.chat_history_video.append({"user": query, "bot": response})
                st.rerun()

        if st.button("🗑️ Clear Chat", key="clear_video_chat"):
            st.session_state.chat_history_video = []
            st.rerun()

