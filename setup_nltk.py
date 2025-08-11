
import nltk

packages = [
    "punkt",
    "averaged_perceptron_tagger",
    "maxent_ne_chunker",
    "words",
    "stopwords",
    "wordnet"
]

for pkg in packages:
    print("Downloading:", pkg)
    nltk.download(pkg)
print("NLTK setup complete.")
