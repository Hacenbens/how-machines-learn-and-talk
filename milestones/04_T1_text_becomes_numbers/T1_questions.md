# T1 · Text becomes numbers · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. With a character tokenizer, what is the vocabulary of the word 'banana'?**

- A) 6 tokens: b, a, n, a, n, a
- B) 3 tokens: a, b, n
- C) 1 token: banana

**2. Why don't LLMs use one token per whole word?**

- A) Words are too short
- B) Any word never seen in training would be unknown, and the vocabulary would be huge
- C) Computers cannot store words

**3. Input x = 'hell'. What is the target y?**

- A) 'ello'
- B) 'hell'
- C) 'o'

**4. Why do we turn token IDs into embedding vectors instead of using the IDs as numbers?**

- A) IDs are labels: ID 43 is not 'more' than ID 39. Learned vectors can carry meaning
- B) Vectors use less memory
- C) IDs are too large

**5. A batch has shape (4, 8). What do 4 and 8 mean?**

- A) 4 characters, 8 batches
- B) 4 sequences (batch size) of 8 tokens (block size)
- C) 4 layers, 8 heads

## Think about it

**Open question 1.** Ask an LLM 'How many r in strawberry?'. Why might it struggle, given what you saw in section 4?

---

## Answers (presenters)

1. **B) 3 tokens: a, b, n** · The vocabulary is the set of unique symbols.
2. **B) Any word never seen in training would be unknown, and the vocabulary would be huge**
3. **A) 'ello'** · Same text shifted by one position: every position predicts the next character.
4. **A) IDs are labels: ID 43 is not 'more' than ID 39. Learned vectors can carry meaning**
5. **B) 4 sequences (batch size) of 8 tokens (block size)**

**Open question 1:** The model never sees letters: it sees a few sub-word tokens such as 'str' + 'aw' + 'berry'. Counting letters means reasoning about pieces it was never directly shown.
