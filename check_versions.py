import importlib.metadata

packages = [
    "tiktoken",
    "sentence-transformers",
    "numpy",
    "faiss-cpu",
    "typing-extensions",
    "langgraph",
    "python-dotenv",
    "ipython",
    "gradio",
    "langchain",
    "langchain-openai"
]

for package in packages:
    try:
        version = importlib.metadata.version(package)
        print(f"{package}=={version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"# {package} not found")
