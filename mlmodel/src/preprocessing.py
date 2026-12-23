"""
==========================================================
IPC Section Prediction System
NLP Preprocessing Module
==========================================================
"""

import re
import string
import contractions

from bs4 import BeautifulSoup

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# ==========================================================
# Initialize Objects
# ==========================================================

lemmatizer = WordNetLemmatizer()

stop_words = set(stopwords.words("english"))

# Keep important negation words
stop_words.discard("not")
stop_words.discard("no")
stop_words.discard("nor")


# ==========================================================
# 1. Lowercase
# ==========================================================

def lowercase(text):
    """
    Convert text to lowercase.
    """
    return text.lower()


# ==========================================================
# 2. Expand Contractions
# ==========================================================

def expand_contractions(text):
    """
    Expand English contractions.

    Example:
    can't -> cannot
    I'm -> I am
    """
    return contractions.fix(text)


# ==========================================================
# 3. Remove HTML
# ==========================================================

def remove_html(text):
    """
    Remove HTML tags.
    """
    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(separator=" ")


# ==========================================================
# 4. Remove URLs
# ==========================================================

def remove_urls(text):
    """
    Remove URLs.
    """
    return re.sub(r"http\S+|www\S+", "", text)


# ==========================================================
# 5. Remove Punctuation
# ==========================================================

def remove_punctuation(text):
    """
    Remove punctuation marks.
    """
    return text.translate(
        str.maketrans("", "", string.punctuation)
    )


# ==========================================================
# 6. Remove Special Characters / Emojis
# ==========================================================

def remove_special_characters(text):
    """
    Remove emojis and special characters.
    Keep only English letters, numbers and spaces.
    """
    return re.sub(r"[^A-Za-z0-9\s]", "", text)


# ==========================================================
# 7. Remove Extra Spaces
# ==========================================================

def remove_extra_spaces(text):
    """
    Remove multiple spaces, tabs and newlines.
    """
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ==========================================================
# 8. Tokenization
# ==========================================================

def tokenize_text(text):
    """
    Convert sentence into list of words.
    """
    return word_tokenize(text)


# ==========================================================
# 9. Stopword Removal
# ==========================================================

def remove_stopwords(tokens):
    """
    Remove stopwords while keeping:
    not, no, nor
    """

    filtered_tokens = [
        word
        for word in tokens
        if word.lower() not in stop_words
    ]

    return filtered_tokens


# ==========================================================
# 10. Lemmatization
# ==========================================================

def lemmatize_text(tokens):
    """
    Lemmatize every token.
    """

    lemmatized_tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]

    return lemmatized_tokens


# ==========================================================
# Complete Preprocessing Pipeline
# ==========================================================

def preprocess_text(text):
    """
    Complete preprocessing pipeline.
    """

    # Handle missing values
    if text is None:
        return ""

    text = str(text)

    # Step 1
    text = lowercase(text)

    # Step 2
    text = expand_contractions(text)

    # Step 3
    text = remove_html(text)

    # Step 4
    text = remove_urls(text)

    # Step 5
    text = remove_punctuation(text)

    # Step 6
    text = remove_special_characters(text)

    # Step 7
    text = remove_extra_spaces(text)

    # Step 8
    tokens = tokenize_text(text)

    # Step 9
    tokens = remove_stopwords(tokens)

    # Step 10
    tokens = lemmatize_text(tokens)

    # Convert back to sentence
    clean_text = " ".join(tokens)

    return clean_text