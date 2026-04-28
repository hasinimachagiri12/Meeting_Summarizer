from summarizer import MeetingSummarizer
from task_extractor import TaskExtractor
from utils import TaskPriorityQueue

def run_meeting_ai_demo():
    # 1. Sample Meeting Transcript
    transcript = """
    John Doe suggested that we need to fix the database latency issues by Friday. 
    Sarah mentioned that she will create the marketing slides for the new product launch. 
    We also discussed the budget, but the main priority is that John Doe must setup the 
    production server by tomorrow morning.
    """

    print("--- Initializing AI Meeting Assistant ---")
    summarizer = MeetingSummarizer()
    extractor = TaskExtractor()
    priority_queue = TaskPriorityQueue()

    # 2. Generate Summary (Gen AI - T5 Model)
    print("\nGenerating Summary...")
    summary = summarizer.generate_summary(transcript)
    print(f"Summary: {summary}")

    # 3. Extract Tasks (NLP - spaCy NER/Dependency Parsing)
    print("\nExtracting Action Items...")
    tasks = extractor.extract_tasks(transcript)

    # 4. Prioritize Tasks (DSA - Priority Queue/Heap)
    # Assigning priority: 1 for "fix" or "server" (critical), 2 for others
    for item in tasks:
        priority = 1 if any(word in item['task'].lower() for word in ["fix", "server"]) else 2
        priority_queue.add_task(priority, f"{item['assignee']}: {item['task']}")

    # 5. Display Organized Output
    print("\n--- Final Action Plan (Sorted by Priority) ---")
    while True:
        next_item = priority_queue.get_next_task()
        if not next_item:
            break
        print(f"[Priority {next_item[0]}] {next_item[1]}")

if __name__ == "__main__":
    run_meeting_ai_demo()