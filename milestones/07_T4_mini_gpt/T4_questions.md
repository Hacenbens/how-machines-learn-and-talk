# T4 · Mini-GPT · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. In a Transformer block, what is the job of attention vs the feed-forward network?**

- A) Attention: tokens exchange information. Feed-forward: each token processes what it gathered
- B) Attention stores facts, feed-forward reads the input
- C) They do the same thing twice

**2. What does a residual connection x = x + f(x) do?**

- A) It deletes the input
- B) Each block adds a correction to the existing representation, which keeps gradients flowing in deep stacks
- C) It doubles the number of parameters

**3. Why use several attention heads instead of one?**

- A) Each head can learn a different kind of relationship in parallel
- B) Heads make the model look at the future
- C) One head cannot be trained

**4. You want a model to write precise code. Which temperature?**

- A) Low (e.g. 0.2): predictable and focused
- B) High (e.g. 1.8): creative
- C) Temperature doesn't matter

**5. Our mini-GPT invents plausible-looking but fake Shakespeare lines. Which LLM limit does this illustrate?**

- A) Context window
- B) Hallucination: trained to be plausible, not guaranteed to be true
- C) Knowledge cutoff

**6. What turns a pre-trained GPT into a helpful assistant like ChatGPT?**

- A) More Shakespeare
- B) Fine-tuning on human-written conversations, then learning from human preferences (RLHF)
- C) A bigger temperature

## Think about it

**Open question 1.** Debate: our model has never 'understood' Shakespeare, yet it writes like him. Does ChatGPT understand, or only predict?

---

## Answers (presenters)

1. **A) Attention: tokens exchange information. Feed-forward: each token processes what it gathered**
2. **B) Each block adds a correction to the existing representation, which keeps gradients flowing in deep stacks**
3. **A) Each head can learn a different kind of relationship in parallel**
4. **A) Low (e.g. 0.2): predictable and focused**
5. **B) Hallucination: trained to be plausible, not guaranteed to be true**
6. **B) Fine-tuning on human-written conversations, then learning from human preferences (RLHF)**

**Open question 1:** There is no single right answer: this is the opening question of the debate. Arguments for 'only predicts': the objective is next-token prediction, and it hallucinates. Arguments for 'some understanding': to predict well at scale, models build internal representations of grammar, facts and reasoning patterns. Ask: what would count as evidence either way?
