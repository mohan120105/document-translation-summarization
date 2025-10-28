"""
Translation module using Facebook's NLLB-200 model
"""

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from typing import List
import config
import os

# Global cache to prevent re-downloading
_model_cache = None
_tokenizer_cache = None


class IndicTranslator:
    """Handles translation using NLLB-200 model"""
    
    def __init__(self):
        global _model_cache, _tokenizer_cache
        self.model = _model_cache
        self.tokenizer = _tokenizer_cache
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model_loaded = (_model_cache is not None)
    
    def load_model(self):
        """Load the NLLB-200 model and tokenizer"""
        global _model_cache, _tokenizer_cache
        
        if self.model_loaded and self.model is not None:
            print("Translation model already loaded from cache!")
            return
        
        print(f"Loading NLLB-200 model on {self.device}...")
        
        try:
            # Load tokenizer and model (will use HuggingFace cache)
            self.tokenizer = AutoTokenizer.from_pretrained(
                config.TRANSLATION_MODEL,
                src_lang=config.SOURCE_LANGUAGE,
                local_files_only=False
            )
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                config.TRANSLATION_MODEL,
                local_files_only=False
            )
            
            # Move model to device
            self.model.to(self.device)
            self.model.eval()
            
            # Cache globally
            _model_cache = self.model
            _tokenizer_cache = self.tokenizer
            
            self.model_loaded = True
            print("Model loaded successfully and cached!")
            
        except Exception as e:
            raise Exception(f"Error loading translation model: {str(e)}")
    
    def translate_text(self, text: str, target_language: str) -> str:
        """
        Translate text from English to target Indian language
        
        Args:
            text: Input text in English
            target_language: Target language code (e.g., 'hin_Deva' for Hindi)
            
        Returns:
            Translated text
        """
        if not self.model_loaded:
            self.load_model()
        
        try:
            # Split text into sentences for better translation
            max_length = 200
            sentences = self._split_into_chunks(text, max_length)
            
            translated_sentences = []
            
            for sentence in sentences:
                if sentence.strip():
                    # Set source language
                    self.tokenizer.src_lang = config.SOURCE_LANGUAGE
                    
                    # Encode the text
                    inputs = self.tokenizer(
                        sentence,
                        return_tensors="pt",
                        padding=True,
                        truncation=True,
                        max_length=max_length
                    ).to(self.device)
                    
                    # Generate translation with target language token
                    with torch.no_grad():
                        translated_tokens = self.model.generate(
                            **inputs,
                            forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(target_language),
                            max_length=max_length,
                            num_beams=5,
                            num_return_sequences=1
                        )
                    
                    # Decode
                    translated = self.tokenizer.batch_decode(
                        translated_tokens,
                        skip_special_tokens=True
                    )[0]
                    
                    translated_sentences.append(translated)
            
            return " ".join(translated_sentences)
            
        except Exception as e:
            raise Exception(f"Error during translation: {str(e)}")
    
    def _split_into_chunks(self, text: str, max_words: int = 200) -> List[str]:
        """
        Split text into smaller chunks for translation
        
        Args:
            text: Input text
            max_words: Maximum words per chunk
            
        Returns:
            List of text chunks
        """
        words = text.split()
        chunks = []
        current_chunk = []
        
        for word in words:
            current_chunk.append(word)
            if len(current_chunk) >= max_words:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        return chunks if chunks else [text]
