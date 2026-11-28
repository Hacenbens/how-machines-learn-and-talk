# T2 · The bigram model: the first machine that talks · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. What does a bigram model use to predict the next character?**

- A) The whole sentence
- B) Only the current (last) character
- C) The previous two words

**2. Why is the loss of a random 65-character model about 4.17?**

- A) It's a constant of PyTorch
- B) −log(1/65) ≈ 4.17: each character gets probability 1/65
- C) Because 65 / 4.17 ≈ 15

**3. The loss went from ~4.7 to ~2.5. What does that mean?**

- A) The model now gives higher probability to the characters that really come next
- B) The model now memorises the whole book
- C) The model is 2.5 times faster

**4. What are 'logits'?**

- A) The final answer
- B) Raw scores for every possible next token; softmax turns them into probabilities
- C) The training data

**5. How does the model generate text?**

- A) It copies sentences from the book
- B) Predict probabilities, sample one token, append it, repeat
- C) It picks words from a dictionary

## Think about it

**Open question 1.** ChatGPT also 'just predicts the next token'. What is the big difference with our bigram?

---

## Answers (presenters)

1. **B) Only the current (last) character**
2. **B) −log(1/65) ≈ 4.17: each character gets probability 1/65**
3. **A) The model now gives higher probability to the characters that really come next**
4. **B) Raw scores for every possible next token; softmax turns them into probabilities**
5. **B) Predict probabilities, sample one token, append it, repeat**

**Open question 1:** Context and scale. ChatGPT looks at thousands of previous tokens through attention, has billions of parameters instead of 4,225, and was trained on far more text. Same task and same loss, a vastly richer model.
