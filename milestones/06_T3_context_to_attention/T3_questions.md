# T3 · From context to attention · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. In the causal mask, why are positions above the diagonal set to −∞ before softmax?**

- A) To make training faster
- B) exp(−∞) = 0, so a token gives zero weight to future tokens
- C) To make the matrix symmetric

**2. In attention, what does the Query of a token represent?**

- A) What the token contains
- B) What the token is looking for
- C) The token's position

**3. Plain averaging gives every past token the same weight. What does attention change?**

- A) Nothing, it is just faster
- B) The weights are computed from the tokens themselves, so each token chooses whom to listen to
- C) It looks at future tokens too

**4. Why do we add position embeddings?**

- A) Attention by itself ignores word order: 'dog bites man' would look like 'man bites dog'
- B) To make the model bigger
- C) To replace the token embeddings

**5. Why divide the scores by √d?**

- A) To keep scores around variance 1 so softmax doesn't become too peaky
- B) To save memory
- C) It is optional decoration

## Think about it

**Open question 1.** Our one-head model is better than the bigram, but its text is still nonsense. What do you think is missing?

---

## Answers (presenters)

1. **B) exp(−∞) = 0, so a token gives zero weight to future tokens**
2. **B) What the token is looking for** · Key = what I contain, Value = what I pass on.
3. **B) The weights are computed from the tokens themselves, so each token chooses whom to listen to**
4. **A) Attention by itself ignores word order: 'dog bites man' would look like 'man bites dog'**
5. **A) To keep scores around variance 1 so softmax doesn't become too peaky**

**Open question 1:** Several heads looking for different relationships, computation after the communication (a feed-forward network), depth (many stacked blocks), plus residual connections and normalisation so that deep stacks train well. That is the Transformer, in the next notebook.
