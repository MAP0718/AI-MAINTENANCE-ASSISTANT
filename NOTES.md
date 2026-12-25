# Assumptions, trade-offs and improvements

## Assumptions

- Complaints and documents are in English.
- A complaint describes one problem.
- A vague complaint is classified as Unknown.
- Priority follows safety risk first, then whether the machine has stopped.

## Trade-offs

- **Simple LLM chain instead of an agent:** the task is one classification step, so an agent would add complexity without much benefit.
- **SQLite:** no server to set up, but it has no user accounts and is not suited to many concurrent writes.
- **Local embeddings:** no embedding API cost, but the model must download once and uses memory on every start.
- **Small chunks with the title added:** each chunk stays identifiable, but a chunk may not hold the whole procedure.
- **Grounding by prompt:** the LLM is told to answer only from the retrieved text. This reduces made-up answers but does not guarantee it.
- **Search always returns 3 chunks:** even unrelated questions get chunks, and the LLM has to refuse.

## Improvements for production

- Handle LLM errors and timeouts with retries and clear error messages.
- Add authentication, especially for `/complaints`.
- Add an evaluation set to measure triage accuracy and answer quality.
- Add a similarity score threshold before calling the LLM.
- Guard against prompt injection in complaints and questions.
- Move to a server database and add automated tests.