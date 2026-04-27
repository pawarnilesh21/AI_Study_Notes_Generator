import streamlit as st
from utils.notes_generator import generate_notes
from utils.mcq_generator import generate_mcqs
from utils.cheatsheet_generator import generate_cheatsheet
from utils.flashcard_generator import generate_flashcards
from utils.pdf_exporter import export_pdf
from utils.docx_exporter import export_docx
import os

st.set_page_config(page_title="AI Study Notes Generator", layout="wide")
st.title("AI Study Notes Generator 📚")
st.subheader("Generate structured notes, MCQs, cheat sheets & flashcards instantly")

# ── Sidebar inputs ──────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    subject = st.text_input("Subject Name", placeholder="e.g. Operating Systems")
    difficulty = st.selectbox("Difficulty Level", ["Beginner", "Intermediate", "Advanced"])
    export_format = st.selectbox("Export Format", ["PDF", "DOCX"])
    st.markdown("---")
    st.info("Paste your topic or syllabus text in the main area, then click **Generate**.")

# ── Main input area ─────────────────────────────────────────────────────────
topic_text = st.text_area(
    "📋 Paste your topic or syllabus here",
    height=180,
    placeholder="e.g. CPU Scheduling: FCFS, SJF, Round Robin, Priority Scheduling. Memory Management: Paging, Segmentation, Virtual Memory..."
)

generate_btn = st.button("🚀 Generate Study Material", use_container_width=True)

# ── Generation logic ────────────────────────────────────────────────────────
if generate_btn:
    if not topic_text.strip():
        st.error("Please enter a topic or syllabus text before generating.")
    elif not subject.strip():
        st.error("Please enter a subject name in the sidebar.")
    else:
        with st.spinner("Generating your study material... please wait ⏳"):
            notes      = generate_notes(topic_text, subject, difficulty)
            mcqs       = generate_mcqs(topic_text, subject, difficulty)
            cheatsheet = generate_cheatsheet(topic_text, subject, difficulty)
            flashcards = generate_flashcards(topic_text, subject, difficulty)

        st.session_state["notes"]      = notes
        st.session_state["mcqs"]       = mcqs
        st.session_state["cheatsheet"] = cheatsheet
        st.session_state["flashcards"] = flashcards
        st.session_state["subject"]    = subject
        st.session_state["difficulty"] = difficulty
        st.success("✅ Study material generated successfully!")

# ── Display results ─────────────────────────────────────────────────────────
if "notes" in st.session_state:
    tab1, tab2, tab3, tab4 = st.tabs(["📝 Notes", "❓ MCQs", "📌 Cheat Sheet", "🃏 Flashcards"])

    with tab1:
        st.markdown("## Structured Notes")
        st.markdown(st.session_state["notes"])

    with tab2:
        st.markdown("## Multiple Choice Questions")
        st.markdown(st.session_state["mcqs"])

    with tab3:
        st.markdown("## Cheat Sheet")
        st.markdown(st.session_state["cheatsheet"])

    with tab4:
        st.markdown("## Flashcards")
        st.markdown(st.session_state["flashcards"])

    # ── Export buttons ───────────────────────────────────────────────────────
    st.markdown("---")
    st.subheader("📥 Download")
    col1, col2 = st.columns(2)

    all_content = {
        "subject":    st.session_state["subject"],
        "difficulty": st.session_state["difficulty"],
        "notes":      st.session_state["notes"],
        "mcqs":       st.session_state["mcqs"],
        "cheatsheet": st.session_state["cheatsheet"],
        "flashcards": st.session_state["flashcards"],
    }

    with col1:
        pdf_bytes = export_pdf(all_content)
        st.download_button(
            label="⬇️ Download PDF",
            data=pdf_bytes,
            file_name=f"{st.session_state['subject'].replace(' ', '_')}_study_notes.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    with col2:
        docx_bytes = export_docx(all_content)
        st.download_button(
            label="⬇️ Download DOCX",
            data=docx_bytes,
            file_name=f"{st.session_state['subject'].replace(' ', '_')}_study_notes.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )
