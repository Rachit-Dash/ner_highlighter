
# NER Highlighter (NLTK + Streamlit)

A simple interactive web app that highlights Named Entities (PERSON, GPE, ORGANIZATION, DATE, ...) using NLTK's `ne_chunk`.

## Files
- `app.py` - Streamlit app
- `setup_nltk.py` - Downloads required NLTK data
- `requirements.txt` - Python dependencies
- `sample_text.txt` - Example input text
- `README.md` - This file

## Quick start
1. (Optional) create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate    # macOS / Linux
   venv\Scripts\activate     # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Download NLTK data (run once):
   ```bash
   python setup_nltk.py
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes
- This project uses NLTK's classical NE chunker (`ne_chunk`). It's rule/statistical based and works well on many inputs but can be less accurate than modern transformer-based NER models (spaCy, HuggingFace models).
- The app highlights contiguous named entities and shows them with different background colors.
