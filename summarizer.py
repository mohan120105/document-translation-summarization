"""
Text summarization module using lightweight transformer models
"""

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import config

# Global cache to prevent re-downloading
_summarizer_model_cache = None
_summarizer_tokenizer_cache = None


class TextSummarizer:
    """Handles text summarization using BART model"""
    
    def __init__(self):
        global _summarizer_model_cache, _summarizer_tokenizer_cache
        self.model = _summarizer_model_cache
        self.tokenizer = _summarizer_tokenizer_cache
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model_loaded = (_summarizer_model_cache is not None)
    
    def load_model(self):
        """Load the summarization model and tokenizer"""
        global _summarizer_model_cache, _summarizer_tokenizer_cache
        
        if self.model_loaded and self.model is not None:
            print("Summarization model already loaded from cache!")
            return
        
        print(f"Loading summarization model on {self.device}...")
        
        try:
            # Load tokenizer and model (will use HuggingFace cache)
            self.tokenizer = AutoTokenizer.from_pretrained(
                config.SUMMARIZATION_MODEL,
                local_files_only=False  # Allow download if not cached
            )
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                config.SUMMARIZATION_MODEL,
                local_files_only=False  # Allow download if not cached
            )
            
            # Move model to device
            self.model.to(self.device)
            self.model.eval()
            
            # Cache globally
            _summarizer_model_cache = self.model
            _summarizer_tokenizer_cache = self.tokenizer
            
            self.model_loaded = True
            print("Summarization model loaded successfully and cached!")
            
        except Exception as e:
            raise Exception(f"Error loading summarization model: {str(e)}")
    
    def summarize_text(
        self,
        text: str,
        max_length: int = None,
        min_length: int = None
    ) -> str:
        """
        Summarize the input text
        
        Args:
            text: Input text to summarize
            max_length: Maximum length of summary
            min_length: Minimum length of summary
            
        Returns:
            Summarized text
        """
        if not self.model_loaded:
            self.load_model()
        
        max_length = max_length or config.MAX_SUMMARY_LENGTH
        min_length = min_length or config.MIN_SUMMARY_LENGTH
        
        try:
            # Handle long texts by splitting into chunks
            max_input_length = 1024
            
            # Tokenize input
            inputs = self.tokenizer(
                text,
                max_length=max_input_length,
                truncation=True,
                return_tensors="pt"
            ).to(self.device)
            
            # Generate summary
            with torch.no_grad():
                summary_ids = self.model.generate(
                    inputs["input_ids"],
                    max_length=max_length,
                    min_length=min_length,
                    length_penalty=2.0,
                    num_beams=4,
                    early_stopping=True
                )
            
            # Decode summary
            summary = self.tokenizer.decode(
                summary_ids[0],
                skip_special_tokens=True
            )
            
            return summary
            
        except Exception as e:
            raise Exception(f"Error during summarization: {str(e)}")
    
    def get_summary_stats(self, original_text: str, summary: str) -> dict:
        """
        Get statistics about the summarization
        
        Args:
            original_text: Original text
            summary: Summarized text
            
        Returns:
            Dictionary with statistics
        """
        original_words = len(original_text.split())
        summary_words = len(summary.split())
        compression_ratio = (1 - summary_words / original_words) * 100 if original_words > 0 else 0
        
        return {
            "original_words": original_words,
            "summary_words": summary_words,
            "compression_ratio": f"{compression_ratio:.1f}%"
        }
