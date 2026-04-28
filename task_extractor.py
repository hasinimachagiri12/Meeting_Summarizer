import spacy

class TaskExtractor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def extract_tasks(self, text):
        doc = self.nlp(text)
        tasks = []
        
        # Using Dependency Parsing to find Action Verbs + Objects
        for sent in doc.sents:
            if any(token.lemma_ in ["setup", "create", "fix", "email", "complete"] for token in sent):
                # Simple logic to find the 'Person' entity as the assignee
                assignee = [ent.text for ent in sent.ents if ent.label_ == "PERSON"]
                tasks.append({
                    "task": sent.text.strip(),
                    "assignee": assignee[0] if assignee else "Unassigned"
                })
        return tasks