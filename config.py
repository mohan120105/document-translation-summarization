"""
Configuration file for supported languages and model settings
"""

# Supported Indian languages for NLLB-200 (using correct NLLB language codes)
INDIAN_LANGUAGES = {
    'Hindi': 'hin_Deva',
    'Bengali': 'ben_Beng',
    'Tamil': 'tam_Tamil',
    'Telugu': 'tel_Telu',
    'Marathi': 'mar_Deva',
    'Gujarati': 'guj_Gujr',
    'Kannada': 'kan_Knda',
    'Malayalam': 'mal_Mlym',
    'Punjabi': 'pan_Guru',
    'Odia': 'ory_Orya',
    'Urdu': 'urd_Arab',
}

# Source language (English)
SOURCE_LANGUAGE = 'eng_Latn'

# Model names - Using lightweight NLLB model (only 1.2GB, supports 200 languages)
TRANSLATION_MODEL = "facebook/nllb-200-distilled-600M"  # Lightweight, 1.2GB
SUMMARIZATION_MODEL = "facebook/bart-large-cnn"

# Model settings
MAX_SUMMARY_LENGTH = 500
MIN_SUMMARY_LENGTH = 100
TRANSLATION_BATCH_SIZE = 4
