import re
from collections import Counter

def summarize_text(text, num_sentences=3):

    sentences = re.split(r'(?<=[.!?]) +', text)
    stop_words = set([
        "the","is","in","and","to","of","a","that","for","on","with","as",
        "this","it","be","are","was","by","an","at","from"
        ])
    words = [w for w in re.findall(r'\w+', text.lower()) if w not in stop_words]
    word_freq = Counter(words)

    sentence_scores = {}

    for sentence in sentences:
        for word in re.findall(r'\w+', sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    ranked_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)

    summary = ranked_sentences[:num_sentences]

    return " ".join(summary)