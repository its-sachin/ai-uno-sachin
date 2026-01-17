from typing import List, Dict
import tiktoken

class Chunker:

    def __init__(self, chunk_size=300, overlap=50):
        self.tokenizer = tiktoken.get_encoding("cl100k_base")
        self.chunk_size = chunk_size
        self.overlap = overlap
        
    def chunk_email(self, email: Dict) -> List[Dict]:

        tokens = self.tokenizer.encode(email['body'])
        chunks = []

        start = 0
        while start < len(tokens):
            end = start + self.chunk_size
            chunk_tokens = tokens[start:end]
            chunk_text = self.tokenizer.decode(chunk_tokens)

            chunks.append({
                "text": chunk_text,
                "metadata": {
                    "email_id": email["id"],
                    "subject": email["subject"],
                    "from_name": email["from_name"],
                    "to_name": email["to_name"],
                    "from_email": email["from_email"],
                    "to_email": email["to_email"]
                }
            })

            start += self.chunk_size - self.overlap

        return chunks