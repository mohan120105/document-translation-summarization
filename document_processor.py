"""
Document processing module to extract text from various file formats
"""

import PyPDF2
import pdfplumber
import docx
from typing import Optional
import io


class DocumentProcessor:
    """Handles extraction of text from different document formats"""
    
    @staticmethod
    def extract_text_from_pdf(file) -> str:
        """
        Extract text from PDF file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text as string
        """
        try:
            # Try using pdfplumber first (better for complex PDFs)
            with pdfplumber.open(file) as pdf:
                text = ""
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                return text.strip()
        except Exception as e:
            # Fallback to PyPDF2
            try:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
            except Exception as e2:
                raise Exception(f"Error extracting PDF text: {str(e2)}")
    
    @staticmethod
    def extract_text_from_docx(file) -> str:
        """
        Extract text from DOCX file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text as string
        """
        try:
            doc = docx.Document(file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting DOCX text: {str(e)}")
    
    @staticmethod
    def extract_text_from_txt(file) -> str:
        """
        Extract text from TXT file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text as string
        """
        try:
            # Read as bytes and decode
            text = file.read().decode('utf-8')
            return text.strip()
        except UnicodeDecodeError:
            # Try with different encoding
            file.seek(0)
            text = file.read().decode('latin-1')
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting TXT text: {str(e)}")
    
    @staticmethod
    def process_document(file, file_type: str) -> str:
        """
        Process document based on file type
        
        Args:
            file: Uploaded file object
            file_type: Type of file (pdf, docx, txt)
            
        Returns:
            Extracted text as string
        """
        file_type = file_type.lower()
        
        if file_type == 'pdf':
            return DocumentProcessor.extract_text_from_pdf(file)
        elif file_type in ['docx', 'doc']:
            return DocumentProcessor.extract_text_from_docx(file)
        elif file_type == 'txt':
            return DocumentProcessor.extract_text_from_txt(file)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
