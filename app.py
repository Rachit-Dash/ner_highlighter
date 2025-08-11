import nltk
import streamlit as st
from nltk import pos_tag, ne_chunk, word_tokenize
from nltk.tree import Tree

# ===============================
# Auto-download NLTK resources
# ===============================
required_packages = {
    'punkt': 'tokenizers/punkt',
    'averaged_perceptron_tagger': 'taggers/averaged_perceptron_tagger',
    'maxent_ne_chunker': 'chunkers/maxent_ne_chunker',
    'words': 'corpora/words'
}

for pkg, path in required_packages.items():
    try:
        nltk.data.find(path)
    except LookupError:
        st.write(f"Downloading NLTK resource: {pkg}...")
        nltk.download(pkg)

# ===============================
# Entity Extraction Function
# ===============================
def extract_entities(text):
    words = word_tokenize(text)
    pos_tags = pos_tag(words)
    tree = ne_chunk(pos_tags)
    spans = []

    for subtree in tree:
        if isinstance(subtree, Tree):
            entity = " ".join([token for token, pos in subtree.leaves()])
            label = subtree.label()
            spans.append((entity, label))
    return spans

# ===============================
# Color Mapping
# ===============================
ENTITY_COLORS = {
    "PERSON": "lightcoral",
    "ORGANIZATION": "lightblue",
    "GPE": "lightgreen",
    "LOCATION": "lightyellow",
    "DATE": "orange",
}

# ===============================
# Streamlit UI
# ===============================
st.set_page_config(page_title="NER Highlighter", page_icon="🖍", layout="wide")
st.title("🖍 Named Entity Recognition (NER) Highlighter")
st.markdown("**Highlighting names, places, dates, organizations from your text using NLTK.**")

user_text = st.text_area("Enter text here:", height=200)

if st.button("Highlight Entities"):
    if user_text.strip():
        entities = extract_entities(user_text)
        highlighted_text = user_text
        for entity, label in entities:
            color = ENTITY_COLORS.get(label, "lightgray")
            highlighted_text = highlighted_text.replace(
                entity,
                f"<span style='background-color:{color}; padding:2px; border-radius:3px'>{entity} ({label})</span>"
            )
        st.markdown(highlighted_text, unsafe_allow_html=True)
    else:
        st.warning("Please enter some text before highlighting.")
