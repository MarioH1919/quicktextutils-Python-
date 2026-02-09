import re
from collections import Counter

def normalize_text(text):


    text = text.strip()                     # führende/abschließende Leerzeichen
    text = re.sub(r'\s+', ' ', text)        # mehrere Leerzeichen/Zeilen zu einem
    text = text.capitalize()                # erster Buchstabe groß
    return text

def extract_emails(text):


    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)

def extract_phone_numbers(text):

    pattern = r'\+?\d[\d -]{7,}\d'
    return re.findall(pattern, text)

def text_stats(text):

    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    words = re.findall(r'\w+', text)
    avg_sentence_length = len(words)/len(sentences) if sentences else 0

    return {
        'words_count': len(words),
        'sentences_count': len(sentences),
        'avg_sentence_length': round(avg_sentence_length, 2)
    }

def summarize_text(text, max_sentences=2):

    sentences = re.split(r'(?<=[.!?]) +', text)
    summary = ' '.join(sentences[:max_sentences])
    return summary
