Meeting Intelligence AI:
Summarizer & Task Extractor An end-to-end NLP pipeline designed to transform unstructured meeting transcripts into concise summaries and prioritized action items. This project leverages Large Language Models (LLMs) for text generation and Classical Data Structures for task management.
Key Features
1. Abstractive Summarization (Gen AI)Utilizes the T5 (Text-to-Text Transfer Transformer) model to generate human-like summaries.Implements a Sliding Window Chunking strategy to handle long transcripts that exceed model token limits.
2.Intelligent Task Extraction (NLP)Employs spaCy's Named Entity Recognition (NER) to identify project stakeholders (Assignees).Uses Dependency Parsing to extract "Action-Object" pairs (e.g., "Fix database," "Create slides") from complex sentences.
3.Priority-Based Scheduling (DSA)Instead of simple lists, tasks are managed via a Min-Heap (Priority Queue).Logic: Tasks containing critical keywords (e.g., "fix," "urgent," "server") are automatically assigned higher priority and pushed to the top of the output.
4.Tech StackCore: Python 3.9+Models: HuggingFace Transformers (T5), spaCy (en_core_web_sm)Library Support: NumPy, PyTorch, Scikit-LearnDSA: Heaps/Priority Queues, Directed Acyclic Graphs. Project StructurePlaintextmeeting-ai-summarizer

├── app.py                # Main execution script (The Controller)
├── summarizer.py         # Gen AI logic for text summarization
├── task_extractor.py     # NLP logic for NER and task identification
├── utils.py              # Data Structures (Priority Queue implementation)
├── requirements.txt      # List of dependencies
└── README.md             # Documentation
 Installation & UsageClone the repository:Bashgit clone https://github.com/yourusername/meeting-ai-summarizer.git
Install dependencies:Bashpip install -r requirements.txt
python -m spacy download en_core_web_sm
Run the Assistant:Bashpython app.py
