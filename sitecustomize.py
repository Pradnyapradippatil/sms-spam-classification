import os
import nltk

nltk_path = os.path.join(os.getcwd(), "nltk_data")
if os.path.isdir(nltk_path):
    nltk.data.path.insert(0, nltk_path)
