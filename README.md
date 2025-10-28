# 📄 Document Translation & Summarization System

A powerful Streamlit-based application that translates documents to major Indian languages and generates concise summaries using open-source lightweight models.

## ✨ Features

- 📤 **Multi-format Support**: Upload PDF, DOCX, or TXT files
- 🌐 **Indian Language Translation**: Translate to 12+ Indian languages using IndicTrans2 (IIT Madras)
- 📋 **Smart Summarization**: Generate concise summaries using BART model
- 🎨 **Interactive UI**: Clean and intuitive Streamlit interface
- 🔒 **Privacy-focused**: All processing happens locally, no external API calls
- 💾 **Download Results**: Export translations and summaries

## 🌍 Supported Languages

- Hindi (हिंदी)
- Bengali (বাংলা)
- Tamil (தமிழ்)
- Telugu (తెలుగు)
- Marathi (मराठी)
- Gujarati (ગુજરાતી)
- Kannada (ಕನ್ನಡ)
- Malayalam (മലയാളം)
- Punjabi (ਪੰਜਾਬੀ)
- Odia (ଓଡ଼ିଆ)
- Assamese (অসমীয়া)
- Urdu (اردو)

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Translation**: IndicTrans2 (AI4Bharat - IIT Madras)
- **Summarization**: BART (Facebook AI)
- **Document Processing**: PyPDF2, pdfplumber, python-docx
- **ML Framework**: PyTorch, Transformers (Hugging Face)

## 📋 Prerequisites

- Python 3.8 or higher
- At least 4GB RAM (8GB recommended)
- GPU optional (CPU works but slower)

## 🚀 Installation

1. **Clone or navigate to the project directory**:
```powershell
cd c:\Users\MOHAN\Documents\translation
```

2. **Create a virtual environment** (recommended):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. **Install dependencies**:
```powershell
pip install -r requirements.txt
```

4. **Download required NLTK data** (if needed):
```python
python -c "import nltk; nltk.download('punkt')"
```

## 🎯 Usage

1. **Start the application**:
```powershell
streamlit run app.py
```

2. **Open your browser** (should open automatically):
   - Default URL: `http://localhost:8501`

3. **Use the application**:
   - Upload a document (PDF/DOCX/TXT)
   - Click "Extract Text" to process the document
   - Select target language from sidebar
   - Click "Translate" to translate to chosen Indian language
   - Click "Summarize" to generate a summary
   - Download the results as needed

## 📁 Project Structure

```
translation/
│
├── app.py                    # Main Streamlit application
├── config.py                 # Configuration and settings
├── document_processor.py     # Document text extraction
├── translator.py             # IndicTrans2 translation module
├── summarizer.py             # BART summarization module
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## ⚙️ Configuration

Edit `config.py` to customize:

- Supported languages
- Model names
- Summary length (min/max)
- Batch sizes

## 🔧 Models Used

### Translation: M2M100
- **Source**: Facebook AI
- **Model**: `facebook/m2m100_418M`
- **Size**: ~500MB
- **Purpose**: English to Indian languages translation

### Summarization: BART
- **Source**: Facebook AI
- **Model**: `facebook/bart-large-cnn`
- **Size**: ~1.6GB
- **Purpose**: Text summarization

**Note**: Models will be automatically downloaded on first use. This may take some time depending on your internet connection.

## 💡 Tips

- **First Run**: The first time you translate or summarize, models will be downloaded automatically. This can take 5-10 minutes.
- **Performance**: GPU significantly speeds up processing. Install PyTorch with CUDA support if you have an NVIDIA GPU.
- **Memory**: For large documents, the application processes text in chunks to avoid memory issues.
- **Language Quality**: IndicTrans2 provides state-of-the-art translation quality for Indian languages.

## 🐛 Troubleshooting

### Models not loading
```powershell
# Clear Hugging Face cache and retry
rm -r ~\.cache\huggingface\
```

### Out of memory errors
- Reduce document size
- Close other applications
- Use CPU instead of GPU (automatic fallback)

### PDF extraction issues
- Ensure PDF is not password-protected
- Try converting scanned PDFs with OCR first

## 🔮 Future Enhancements

- [ ] Support for more file formats (RTF, ODT)
- [ ] Batch processing multiple files
- [ ] OCR for scanned documents
- [ ] Translation between Indian languages
- [ ] Custom summary length per language
- [ ] Export to multiple formats (PDF, DOCX)

## 📝 License

This project uses open-source models and libraries. Please refer to individual model licenses:
- IndicTrans2: [MIT License](https://github.com/AI4Bharat/IndicTrans2)
- BART: [Apache 2.0](https://huggingface.co/facebook/bart-large-cnn)

## 🙏 Acknowledgments

- **AI4Bharat** (IIT Madras) for IndicTrans2
- **Facebook AI** for BART
- **Hugging Face** for the transformers library
- **Streamlit** for the amazing web framework

## 📧 Support

For issues, questions, or contributions, please create an issue in the repository.

---

**Built with ❤️ using open-source models**
