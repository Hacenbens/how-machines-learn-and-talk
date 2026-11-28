# L1 · From rules to learning · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. In machine learning, what goes INTO the computer and what comes OUT?**

- A) Rules + data in, answers out
- B) Data + answers in, rules (the model) out
- C) Only answers in, data out

**2. Our spam data has a label (spam / not spam) for every email. Which learning style is that?**

- A) Supervised
- B) Unsupervised
- C) Reinforcement

**3. Where does the 'knowledge' of the learned spam filter live?**

- A) In if/else statements
- B) In the weights: numbers learned from data
- C) In the internet

**4. Which of these is AI but NOT machine learning?**

- A) A neural network recognising cats
- B) ChatGPT
- C) Deep Blue's hand-tuned chess rules

## Think about it

**Open question 1.** Our learned filter would be fooled by 'fr3e m0ney' too. What would fix it?

---

## Answers (presenters)

1. **B) Data + answers in, rules (the model) out** · We give examples with answers; the computer produces the rules, i.e. the model.
2. **A) Supervised** · Labelled examples = supervised learning (flashcards with the answer on the back).
3. **B) In the weights: numbers learned from data** · The weights are the model.
4. **C) Deep Blue's hand-tuned chess rules** · Rule-based systems are AI, but they do not learn from data.

**Open question 1:** More (and more varied) training data that contains these tricks. A model only knows what its data shows it. Real filters also look at characters, not only whole words, which is exactly why LLMs use *tokens* (Part II).
