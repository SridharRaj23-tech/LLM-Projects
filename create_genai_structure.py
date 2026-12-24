
from pathlib import Path

# Root directory
ROOT = Path(
    r"C:\Users\sridh\OneDrive\Bosscoder\LLM\Projects\GitProjects\LLM_Projects"
)

# GenAI project folders
folders = [
    "01_Python_Fundamentals",

    "02_Machine_Learning/Supervised_Learning",
    "02_Machine_Learning/Unsupervised_Learning",
    "02_Machine_Learning/Model_Evaluation",

    "03_Deep_Learning/Neural_Networks",
    "03_Deep_Learning/CNN",
    "03_Deep_Learning/Transformers",

    "04_LLM_Fundamentals/Prompt_Engineering",
    "04_LLM_Fundamentals/Tokenization",
    "04_LLM_Fundamentals/Embeddings",
    "04_LLM_Fundamentals/Attention",

    "05_Generative_AI/OpenAI_Projects",
    "05_Generative_AI/Gemini_Projects",
    "05_Generative_AI/HuggingFace_Projects",

    "06_RAG_Projects/Basic_RAG",
    "06_RAG_Projects/Advanced_RAG",
    "06_RAG_Projects/Enterprise_RAG_Chatbot",
    "06_RAG_Projects/Multimodal_RAG",

    "07_Agentic_AI/ReAct_Agents",
    "07_Agentic_AI/LangGraph",
    "07_Agentic_AI/Multi_Agent_Systems",

    "08_Fine_Tuning/LoRA",
    "08_Fine_Tuning/QLoRA",
    "08_Fine_Tuning/PEFT",

    "09_AI_Applications/AI_Notes_Summarisation",
    "09_AI_Applications/Resume_ATS",
    "09_AI_Applications/Interview_Coach",
    "09_AI_Applications/Document_QA",

    "10_Advanced_GenAI/MCP",
    "10_Advanced_GenAI/AI_Safety",
    "10_Advanced_GenAI/Evaluation",

    "11_Deployment/FastAPI",
    "11_Deployment/Streamlit",
    "11_Deployment/Docker",
    "11_Deployment/Azure",

    "12_Resources/Notes",
    "12_Resources/Datasets",
    "12_Resources/Research_Papers",
    "12_Resources/Interview_Preparation",
]

# Create root directory
ROOT.mkdir(parents=True, exist_ok=True)

# Create folders
for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)

# Create root files
files = [
    "README.md",
    ".gitignore",
    ".env.example",
    "requirements.txt",
]

for filename in files:
    file_path = ROOT / filename
    if not file_path.exists():
        file_path.touch()

print("\nGenAI project structure created successfully!")
print(f"\nLocation: {ROOT}")
print(f"Total folders configured: {len(folders)}")
print("\nProject directory tree:")

for item in sorted(ROOT.rglob("*")):
    if item.is_dir():
        print(f"[DIR]  {item.relative_to(ROOT)}")
    else:
        print(f"[FILE] {item.relative_to(ROOT)}")
