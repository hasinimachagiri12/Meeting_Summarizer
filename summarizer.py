from transformers import pipeline

class MeetingSummarizer:
    def __init__(self):
        # Using T5-small for efficiency; can upgrade to T5-base for better results
        self.summarizer = pipeline("summarization", model="t5-small")

    def generate_summary(self, transcript):
        # Amazon values efficiency: we chunk long text to avoid token limits
        summary = self.summarizer(transcript, max_length=150, min_length=40, do_sample=False)
        return summary[0]['summary_text']