"""
Document Translation and Summarization App
A Streamlit application for translating documents to Indian languages and summarizing content
"""

import streamlit as st
import os
from document_processor import DocumentProcessor
from translator import IndicTranslator
from summarizer import TextSummarizer
import config
import io


# Page configuration
st.set_page_config(
    page_title="Document Translation & Summarization",
    page_icon="📄",
    layout="wide"
)

# Initialize session state with singleton instances
if 'translator' not in st.session_state:
    st.session_state.translator = IndicTranslator()
if 'summarizer' not in st.session_state:
    st.session_state.summarizer = TextSummarizer()
if 'extracted_text' not in st.session_state:
    st.session_state.extracted_text = ""
if 'translated_text' not in st.session_state:
    st.session_state.translated_text = ""
if 'summary' not in st.session_state:
    st.session_state.summary = ""


def main():
    # Header
    st.title("📄 Document Translation & Summarization System")
    st.markdown("### Translate documents to Indian languages and generate summaries")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Language selection
        st.subheader("Translation Settings")
        target_language_name = st.selectbox(
            "Select Target Language",
            options=list(config.INDIAN_LANGUAGES.keys()),
            index=0
        )
        target_language_code = config.INDIAN_LANGUAGES[target_language_name]
        
        st.subheader("Summarization Settings")
        summarize_original = st.checkbox("Summarize Original (English)", value=True)
        summarize_translated = st.checkbox("Summarize Translated Text", value=False)
        
        max_summary_length = st.slider(
            "Max Summary Length (words)",
            min_value=50,
            max_value=500,
            value=150,
            step=50
        )
        
        st.markdown("---")
        st.markdown("### 📝 Supported Formats")
        st.markdown("- PDF (.pdf)")
        st.markdown("- Word (.docx)")
        st.markdown("- Text (.txt)")
        
        st.markdown("---")
        st.markdown("### 🔧 Models Used")
        st.markdown("- **Translation**: NLLB-200 (Meta AI)")
        st.markdown("- **Summarization**: BART")
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload Document")
        uploaded_file = st.file_uploader(
            "Choose a file",
            type=['pdf', 'docx', 'txt'],
            help="Upload a PDF, DOCX, or TXT file"
        )
        
        if uploaded_file is not None:
            # Display file details
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            file_details = {
                "Filename": uploaded_file.name,
                "File size": f"{uploaded_file.size / 1024:.2f} KB",
                "File type": uploaded_file.type
            }
            st.json(file_details)
            
            # Extract text button
            if st.button("🔍 Extract Text", type="primary"):
                with st.spinner("Extracting text from document..."):
                    try:
                        # Get file extension
                        file_extension = uploaded_file.name.split('.')[-1]
                        
                        # Process document
                        doc_processor = DocumentProcessor()
                        st.session_state.extracted_text = doc_processor.process_document(
                            uploaded_file,
                            file_extension
                        )
                        
                        st.success("✅ Text extracted successfully!")
                        
                    except Exception as e:
                        st.error(f"❌ Error extracting text: {str(e)}")
    
    with col2:
        st.header("📊 Document Statistics")
        if st.session_state.extracted_text:
            text = st.session_state.extracted_text
            stats = {
                "Total Characters": len(text),
                "Total Words": len(text.split()),
                "Total Lines": len(text.split('\n')),
                "Estimated Reading Time": f"{len(text.split()) // 200} min"
            }
            
            # Display stats in columns
            stat_cols = st.columns(4)
            for idx, (key, value) in enumerate(stats.items()):
                with stat_cols[idx % 4]:
                    st.metric(label=key, value=value)
    
    # Display extracted text
    if st.session_state.extracted_text:
        st.markdown("---")
        st.header("📝 Extracted Text")
        with st.expander("View Original Text", expanded=False):
            st.text_area(
                "Original Document Text",
                st.session_state.extracted_text,
                height=300,
                disabled=True
            )
        
        # Action buttons
        st.markdown("### 🚀 Actions")
        action_col1, action_col2, action_col3 = st.columns(3)
        
        with action_col1:
            if st.button("🌐 Translate", type="primary", use_container_width=True):
                with st.spinner(f"Translating to {target_language_name}..."):
                    try:
                        # Translate using cached model
                        st.session_state.translated_text = st.session_state.translator.translate_text(
                            st.session_state.extracted_text,
                            target_language_code
                        )
                        
                        st.success(f"✅ Translated to {target_language_name}!")
                        
                    except Exception as e:
                        st.error(f"❌ Translation error: {str(e)}")
        
        with action_col2:
            if st.button("📋 Summarize", type="primary", use_container_width=True):
                with st.spinner("Generating summary..."):
                    try:
                        # Summarize based on settings using cached model
                        if summarize_original:
                            st.session_state.summary = st.session_state.summarizer.summarize_text(
                                st.session_state.extracted_text,
                                max_length=max_summary_length
                            )
                        elif summarize_translated and st.session_state.translated_text:
                            st.session_state.summary = st.session_state.summarizer.summarize_text(
                                st.session_state.translated_text,
                                max_length=max_summary_length
                            )
                        else:
                            st.warning("⚠️ Please enable summarization option in sidebar")
                            st.session_state.summary = ""
                        
                        if st.session_state.summary:
                            st.success("✅ Summary generated!")
                        
                    except Exception as e:
                        st.error(f"❌ Summarization error: {str(e)}")
        
        with action_col3:
            if st.button("🔄 Clear All", use_container_width=True):
                st.session_state.extracted_text = ""
                st.session_state.translated_text = ""
                st.session_state.summary = ""
                st.rerun()
        
        # Display results
        st.markdown("---")
        
        # Translated text
        if st.session_state.translated_text:
            st.header(f"🌐 Translated Text ({target_language_name})")
            st.text_area(
                f"Translation in {target_language_name}",
                st.session_state.translated_text,
                height=300,
                disabled=True,
                key="translated_display"
            )
            
            # Download button for translation
            st.download_button(
                label=f"⬇️ Download Translation ({target_language_name})",
                data=st.session_state.translated_text,
                file_name=f"translated_{target_language_name.lower()}.txt",
                mime="text/plain"
            )
        
        # Summary
        if st.session_state.summary:
            st.header("📋 Summary")
            st.info(st.session_state.summary)
            
            # Summary statistics
            if st.session_state.summarizer:
                stats = st.session_state.summarizer.get_summary_stats(
                    st.session_state.extracted_text,
                    st.session_state.summary
                )
                st.markdown(f"**Original**: {stats['original_words']} words | "
                          f"**Summary**: {stats['summary_words']} words | "
                          f"**Compression**: {stats['compression_ratio']}")
            
            # Download button for summary
            st.download_button(
                label="⬇️ Download Summary",
                data=st.session_state.summary,
                file_name="summary.txt",
                mime="text/plain"
            )
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <p>Built with ❤️ using Streamlit, NLLB-200, and BART</p>
            <p>Open-source models • No API costs • Privacy-focused</p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
