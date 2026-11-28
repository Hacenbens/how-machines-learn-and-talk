# L2 · One neuron and gradient descent · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. What are the four steps of the learning loop, in order?**

- A) Adjust, predict, repeat, measure
- B) Predict, measure, adjust, repeat
- C) Measure, predict, repeat, adjust

**2. With lr = 1.1 on L(w) = (w−3)², what happened?**

- A) It converged very fast
- B) It crawled slowly
- C) It overshot and diverged

**3. In the gradient-descent update w ← w − lr · dL/dw, why the minus sign?**

- A) The gradient points uphill, so we step the opposite way
- B) To keep w negative
- C) It is a convention, it could be +

**4. What does the activation function add to a neuron?**

- A) More inputs
- B) A non-linearity: it turns the weighted sum into an output
- C) A bias

**5. Why can one neuron learn AND but not XOR?**

- A) XOR needs more data
- B) One neuron draws a single straight line; XOR is not linearly separable
- C) The learning rate was too small

## Think about it

**Open question 1.** Backpropagation is like a group project with a bad grade. Explain the analogy in your own words.

---

## Answers (presenters)

1. **B) Predict, measure, adjust, repeat**
2. **C) It overshot and diverged** · Each step multiplies the error by (1 − 2·lr) = −1.2: it grows and flips sign.
3. **A) The gradient points uphill, so we step the opposite way**
4. **B) A non-linearity: it turns the weighted sum into an output** · Without non-linear activations, stacked layers collapse into one linear function.
5. **B) One neuron draws a single straight line; XOR is not linearly separable**

**Open question 1:** We trace back, link by link, how much each member (each weight) contributed to the final error. Each weight is then corrected in proportion to its share of the blame: that share is the gradient.
