import spacy
from spacy.matcher import PhraseMatcher
from skills import TECHNICAL_SKILLS

nlp = spacy.load("en_core_web_sm")

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

patterns = [nlp.make_doc(skill) for skill in TECHNICAL_SKILLS]

matcher.add("SKILLS", patterns)

def extract_skills(text):
    doc = nlp(text)

    matches = matcher(doc)

    found_skills = set()

    for match_id, start, end in matches:
        skill = doc[start:end].text.lower()
        found_skills.add(skill)

    return list(found_skills)