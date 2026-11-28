# 48. RAG (retrieval-augmented generation)

*Level: Hard*

## 1. One-line definition

RAG finds relevant documents first, then gives them to an AI model so its answer is based on them.

## 2. Everyday analogy

An open-book exam: you look up the right pages before you answer.

## 3. Diagram

```mermaid
flowchart LR
    Q[Question] --> R[Retrieve relevant passages]
    R --> P["Build prompt: question + passages"]
    P --> L[Language model]
    L --> A[Answer with sources]
    D[(Your documents)] --> R
```

## 4. How it works

1. Prepare: split your documents into chunks, create an embedding for each, and store them in a vector database (often with a keyword index too).
2. At question time: embed the question and retrieve the most relevant chunks.
3. Put those chunks into the prompt and tell the model to answer only from them, and to say so when the answer is not there.
4. Return the answer, ideally with references to the sources.
5. Quality depends mostly on retrieval: chunk size, good embeddings and filters matter.
6. The demo retrieves from a few passages and answers only from the retrieved text, with no external calls.

## 5. Trade-offs

**Use it when:**

- Answers based on private or fresh documents, and to cut down made-up answers.

**Be careful when:**

- Assuming RAG removes mistakes. The model can still misread the sources.
- Sending sensitive documents to users who should not see them. Apply access checks during retrieval.

## 6. Real-world example

A support bot answers questions using the company's help pages, and links the page it used.

## 7. AI-era note

RAG is itself the AI-era pattern. Evaluate it by checking both retrieval (did we find the right passage?) and answers (did the model use it faithfully?).

## 8. Common interview questions

**Q: Why use RAG instead of fine-tuning?**

A: RAG can use fresh or private documents without retraining, and lets you show sources.

**Q: What are the two main stages?**

A: Retrieval, then generation.

**Q: How do you reduce wrong answers?**

A: Better retrieval, a prompt that limits the answer to the sources, and permission to say 'I don't know'.

## Try the demo

From this folder (Python 3.10 or newer, standard library only):

```bash
python demo.py          # prints a clear before/after
python -m unittest test_demo   # run the tests
```

## 9. Links

- [Previous: 47. Embeddings and vector databases](../../hard/47-embeddings-vector-db/README.md)
- [Next: 49. Serving AI models](../../hard/49-serving-ai-models/README.md)
- [Back to the index](../../README.md#the-50-concepts)
