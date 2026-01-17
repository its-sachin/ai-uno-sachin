# Mini RAG System

## Solution

```
Start Time: 11:16PM
```

### Assumptions:

- Email filenames follow the format: `email_XXX.txt`, where `XXX` is a numeric identifier.
- All Emails are correctly structured in the format provided
  - Subject line
  - Sender and receiver information
  - Body content
- Questions are scoped to multiple emails
- Metdata like sender, reciever emails and subject cannot be used while querying (it's nice if we had used them and I have added them in the chunks, but provided time constraint, I've skipped them while retrieval)
- The dataset is small (around 100 emails), so in-memory indexing is acceptable.

### How to Run:

1. Install dependencies

```
pip install -r requirements.txt
```

2. Run [test.ipynb](test.ipynb) to test the working of retrieval system (includes chunking, embedding, indexing, retrieval)
3. Run [run.ipynb](run.ipynb) to run the full pipeline (includes chunking, embedding, indexing, retrieval and generation)
4. To run [run.ipynb](run.ipynb) you should have set `OPENAI_API_KEY` in your environment variables or .env file in local directory

### Code Files Overview

#### [Parser](Parser.py)

- Parses raw email text into structured fields:
  - subject
  - sender and receiver (name + email)
  - body
  - ID (derived from filename)

- Assumes consistent email formatting.

#### [Chunker](Chunker.py)

- Splits each email body into overlapping token-based chunks.
- Uses a fixed chunk size and overlap to preserve local context.
- Ensures chunks never mix content from different emails.
- Attaches metadata to each chunk.

#### [Retriever](Retriever.py)

- Generates embeddings using a sentence-transformer model.
- Builds a FAISS vector index for similarity search.
- Retrieves top-k relevant chunks for a given query.

#### [Deduplication Utilities](run.ipynb)

- Inside  [run.ipynb](run.ipynb)
- Removes duplicate or near-duplicate chunks caused by overlap.
- Prevents redundant embeddings and improves retrieval diversity.

---

### Design Choices and Tradeoffs

- **FAISS instead of a vector database**
  Chosen for simplicity, transparency, and because persistence and distributed search are unnecessary at this scale.

- **Chunk size = 50**
  Too big chunk size is simply picking the whole email, wheareas too small chunk gives worse performance

- **Metadata stored outside the vector index**
  Enables application-layer filtering and re-ranking without coupling to a specific vector DB.

- **Prompt-based hallucination control**
  Generation is constrained to retrieved context, with explicit fallback when information is missing.

- **Single Responsibility Principle**
   Created seperate classes for different steps (parsing, chunking, retrieval, generation) so that in production we would only need to change the single file if some logic is needed to be updated. For Example if we need to add Persistence, only [Retriever](Retriever.py) is needed to be updated.
---

### Scope of Improvements

If this system were extended beyond the assignment scope:

1. **Metadata-aware filtering inside retrieval**
   - Support date, sender, or subject-based filtering. Although this information is present in chunks, it's not used while retrieval.

2. **Re-ranking**
   - Add a cross-encoder or heuristic re-ranker for higher precision.

3. **Persistence**
   - Persist embeddings and index to disk.
   - Replace FAISS with a production-grade vector database if needed.

---

```
Time: 75 Minutes
```

## Problem

Build a Retrieval-Augmented Generation (RAG) pipeline that can process documents, retrieve relevant information, and generate answers to questions.

## Dataset

A dataset of 100 synthetic emails is provided in the `emails/` directory. Each email contains:

- Subject line
- Sender and receiver information (from a pool of 200 unique people)
- Body content (100+ words) with diverse topics including:
  - Project updates
  - Meeting requests
  - Budget approvals
  - Technical issues
  - Client feedback
  - Team announcements
  - Deadline extensions
  - Training opportunities
  - Vendor proposals
  - Performance reviews

Use this dataset to test your RAG system's ability to:

- Chunk and process email documents
- Retrieve relevant information based on queries
- Generate accurate answers using the retrieved context

## Requirements

Your RAG system should implement:

1. **Document Chunking**
   - Split documents into appropriate chunks
   - Handle different document types and sizes
   - Explain your chunking strategy

2. **Embedding**
   - Generate embeddings for document chunks
   - Choose an appropriate embedding model
   - Store embeddings efficiently

3. **Retrieval**
   - Implement similarity search to find relevant chunks
   - Handle query embedding and matching
   - Return top-k most relevant results

4. **Generation**
   - Use retrieved context to generate answers
   - Design effective prompts
   - Integrate with a language model

## Constraints

- Do not use end-to-end RAG frameworks (e.g., LangChain, LlamaIndex)
- Build core components yourself or use individual libraries
- Document your design choices and tradeoffs
- Explain your approach to quality evaluation

## Submission

- Create a public git repository containing your submission and share the repository link
- Do not fork this repository or create pull requests
