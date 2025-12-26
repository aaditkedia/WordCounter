import os

# Try to import pypdf, handle the case where it's missing gracefully
try:
    import pypdf
except ImportError:
    pypdf = None

class WordCountBackend:
    def __init__(self):
        self.pypdf_available = pypdf is not None

    def get_word_count(self, text):
        """Standard word count logic."""
        if not text:
            return 0
        return len(text.split())

    def read_text_file(self, filepath):
        """Reads a standard .txt file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read(), None # Return text, error=None
        except Exception as e:
            return "", f"Error reading text file: {str(e)}"

    def read_pdf_file(self, filepath):
        """Reads a .pdf file using pypdf."""
        if not self.pypdf_available:
            return "", "The 'pypdf' library is not installed.\nPlease run: pip install pypdf"

        text_content = ""
        try:
            reader = pypdf.PdfReader(filepath)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text_content += extracted + " "
            return text_content, None
        except Exception as e:
            return "", f"Error reading PDF: {str(e)}"

    def process_input(self, file_path, manual_text):
        """
        Decides whether to process a file or manual text.
        Returns: (word_count, error_message)
        """
        final_text = ""
        error = None

        # Priority 1: File Input
        if file_path:
            ext = os.path.splitext(file_path)[1].lower()
            if ext == ".pdf":
                final_text, error = self.read_pdf_file(file_path)
            elif ext == ".txt":
                final_text, error = self.read_text_file(file_path)
            else:
                return 0, "Unsupported file format."
        
        # Priority 2: Manual Text Input (if no file selected)
        else:
            final_text = manual_text

        if error:
            return 0, error

        count = self.get_word_count(final_text)
        return count, None