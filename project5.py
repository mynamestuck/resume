"""
Project 5 - Text Processing and Named Entity Analysis

This program reads text from either:
- A local file
- A URL
- Or a default URL if none is provided
- The current URL provided is the script of episode 26 of Neon Genesis Evangelion (https://www.oocities.org/gorene/text/Episode26.txt)

It performs Named Entity Recognition (NER) using:
1. spaCy 
2. A heuristic regex-based fallback method (spaCy was not working so I used copolit to give me this as a work around)

The program then prints:
- Top named entities overall
- Top PERSON entities
- Top location (GPE) entities
- Top organization (ORG) entities
"""

from pathlib import Path
import argparse
import hashlib
import operator
import re
import sys


# Directory used for caching downloaded text files
CACHE_DIR = Path("cs_110_content/text_cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def _url_to_filename(url: str) -> Path:
    """
    Converts a URL into a short hashed filename for caching.
    """
    url_hash = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    return CACHE_DIR / f"{url_hash}.txt"


def fetch_text_from_url(url: str) -> str:
    """
    Fetch text content from a URL and cache it locally.
    If the URL has already been downloaded, load from cache.
    """
    try:
        import requests
    except Exception:
        print("requests not installed; cannot fetch URL.")
        return ""

    cache_path = _url_to_filename(url)
    try:
        if not cache_path.exists():
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            cache_path.write_text(resp.text, encoding="utf-8")
        return cache_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Failed to fetch URL: {e}")
        return ""


def read_text_from_file(path: str) -> str:
    """
    Read text from a local file.
    """
    p = Path(path)
    if not p.exists():
        print(f"File not found: {path}")
        return ""
    return p.read_text(encoding="utf-8")


def get_word_counts(tokens):
    """
    Count occurrences of tokens.
    """
    counts = {}
    for t in tokens:
        counts[t] = counts.get(t, 0) + 1
    return counts


def top_n_from_counts(counts: dict, n: int = 15):
    """
    Return the top N items sorted by frequency.
    """
    return sorted(counts.items(), key=operator.itemgetter(1), reverse=True)[:n]


def try_load_spacy_model():
    """
    Attempt to load spaCy's English model.
    Returns the model if available, otherwise None.
    """
    try:
        import spacy
        try:
            nlp = spacy.load("en_core_web_sm", exclude=["parser"])
            return nlp
        except Exception:
            return None
    except Exception:
        return None


def spacy_named_entities(nlp, text: str):
    """
    Perform Named Entity Recognition using spaCy.
    Returns:
    - Overall entity counts
    - Entity counts grouped by label
    """
    doc = nlp(text)
    ent_counts = {}
    by_label = {}

    for ent in doc.ents:
        label = ent.label_
        text_key = ent.text.strip()

        ent_counts[text_key] = ent_counts.get(text_key, 0) + 1

        by_label.setdefault(label, {})
        by_label[label][text_key] = by_label[label].get(text_key, 0) + 1

    return ent_counts, by_label


def tokenize_and_clean_words(text: str):
    """
    Tokenize text into words and clean them.
    Removes punctuation, converts to lowercase, and filters out common stopwords.
    """
    # Common English stopwords
    stopwords = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "with", "by", "from", "up", "about", "into", "through", "during",
        "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
        "do", "does", "did", "will", "would", "could", "should", "may", "might", "must",
        "can", "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
        "this", "that", "these", "those", "what", "which", "who", "where", "when", "why", "how"
    }
    
    # Split into words and clean
    words = re.findall(r"\b[a-z]+\b", text.lower())
    
    # Filter out stopwords and keep only words with 2+ characters
    cleaned = [w for w in words if w not in stopwords and len(w) > 1]
    return cleaned


def heuristic_named_entities(text: str):
    """
   Fallback named entity detection using regular expressions.
   Finds capitalized words and sorts them into basic groups like PERSON, GPE, ORG, or MISC.
    """
    matches = re.findall(r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,3})\b", text)

    counts = {}
    by_label = {"PERSON": {}, "GPE": {}, "ORG": {}, "MISC": {}}

    org_indicators = ["Inc", "Ltd", "LLC", "Co", "Company", "Corp",
                      "Corporation", "University", "College", "Bank", "Agency"]

    place_indicators = ["City", "Town", "County", "State",
                        "Province", "Island", "Beach"]

    honorifics = ["Mr", "Mrs", "Ms", "Dr", "Sir", "Lady"]

    for m in matches:
        key = m.strip()
        counts[key] = counts.get(key, 0) + 1

        label = "MISC"

        if any(ind in key for ind in org_indicators):
            label = "ORG"
        elif any(ind in key for ind in place_indicators):
            label = "GPE"
        elif any(h in key for h in honorifics) or len(key.split()) >= 2:
            label = "PERSON"
        else:
            label = "GPE"

        by_label.setdefault(label, {})
        by_label[label][key] = by_label[label].get(key, 0) + 1

    return counts, by_label


# Default text source if none provided
DEFAULT_URL = (
    "https://subslikescript.com/series/Neon_Genesis_Evangelion-112159/season-1/episode-26-Take_care_of_yourself")



def main():
    """
    Main execution function:
    - Parses command line arguments
    - Loads text
    - Runs named entity analysis
    - Prints results
    """
    parser = argparse.ArgumentParser(description="Project 5 text analysis")
    group = parser.add_mutually_exclusive_group()

    group.add_argument("--file", help="Path to a local text file")
    group.add_argument("--url", help="URL to fetch text from")

    parser.add_argument("--top", type=int, default=10,
                        help="Top N entities to show")

    args = parser.parse_args()

    # Determine text source
    if args.file:
        text = read_text_from_file(args.file)
    elif args.url:
        text = fetch_text_from_url(args.url)
    else:
        print("No source provided — using default sample text (cached).")
        text = fetch_text_from_url(DEFAULT_URL)

        if not text:
            text = (
                "It is a truth universally acknowledged, that a single man in possession "
                "of a good fortune, must be in want of a wife."
            )

    if not text:
        print("No text available to analyze. Exiting.")
        sys.exit(1)

    # Word frequency analysis
    print("\n" + "="*60)
    print("TOP 15 MOST FREQUENT WORDS")
    print("="*60)
    words = tokenize_and_clean_words(text)
    word_counts = get_word_counts(words)
    for word, count in top_n_from_counts(word_counts, 15):
        print(f"{word}: {count}")

    # Attempt spaCy NER
    nlp = try_load_spacy_model()

    if nlp:
        print("\nspaCy model loaded — performing named entity analysis.")
        ent_counts, by_label = spacy_named_entities(nlp, text)

        print("\nTop named entities (overall):")
        for e, c in top_n_from_counts(ent_counts, args.top):
            print(f"{e}: {c}")

        for label in ("PERSON", "GPE", "ORG"):
            print(f"\nTop {label} entities:")
            label_counts = by_label.get(label, {})
            if not label_counts:
                print("(none detected)")
                continue
            for e, c in top_n_from_counts(label_counts, args.top):
                print(f"{e}: {c}")

    else:
        print("\nspaCy model not available — running heuristic entity analysis.")
        ent_counts_h, by_label_h = heuristic_named_entities(text)

        print("\nTop named entities (overall):")
        for e, c in top_n_from_counts(ent_counts_h, args.top):
            print(f"{e}: {c}")

        for label in ("PERSON", "GPE", "ORG"):
            print(f"\nTop {label} entities:")
            label_counts = by_label_h.get(label, {})
            if not label_counts:
                print("(none detected)")
                continue
            for e, c in top_n_from_counts(label_counts, args.top):
                print(f"{e}: {c}")


if __name__ == "__main__":
    main()


"""
Top 15 Words Findings
o List the top 15 most frequent words from your cleaned text
br: 1069
your: 35
hate: 34
no: 28
yourself: 25
don: 25
my: 23
as: 20
re: 20
myself: 20
others: 19
world: 19
class: 17
one: 17
not: 17
o Do these words accurately reflect the text’s main themes or topics?
Not entirely, I do not know what BR is but I was unable to fix it.
o Are there any surprising words in the top 15? Any surprising omissions?
Honestly, nothing shocking whatsoever. Matbe just BR and Don. I expected more words like "Shinji" or "Asuka" to be in the top 15 but they were not.
2. Content Insights
o What can you infer about the text based on these frequent words?
I can infer that the text is about self-hate and the struggle of the main character to accept themselves. The words "yourself", "myself", "hate", and "others" suggest themes of self-identity, internal conflict, and social isolation. The presence of "world" and "class" may indicate a broader commentary on society or the environment the characters inhabit.
o Do the words reveal the genre, tone, or subject matter?
I kind of infer the theme is sad but refulffilling. It acts as introspection and self-reflection of a character and his work. 
o How well do word frequencies capture the text’s essence?
Not very well, as the text is extremely personal, emotional, and a nuanced reflection of the author's emotional state.
"""
