from quicktextutils import normalize_text, extract_emails, text_stats, summarize_text

text = """
  Hallo Welt! Mein Name ist Max. 
  Meine E-Mail ist      max.mustermann@example.com.  
  Ich liebe Python-Programmierung.
"""


print(normalize_text(text))



print(extract_emails(text))



print(text_stats(text))


# Zusammenfassung
print(summarize_text(text, max_sentences=2))

