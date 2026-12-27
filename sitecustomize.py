import os
import nltk

nltk_path = os.path.join(
    os.path.dirname(__file__),
    "nltk_data"
)

nltk.data.path.insert(0, nltk_path)