# L3 · Neural networks · Questions

*How does the machine learn and talk?* · UMC Bot × House of AI

These checkpoint questions also appear, clickable, at the end of the notebook.

## Checkpoint questions

**1. How many parameters does a 3-4-4-2 network have?**

- A) 36
- B) 46
- C) 10

**2. What does training actually change inside a network?**

- A) The number of layers
- B) The numbers in the weight matrices and biases
- C) The input images

**3. The overfit curve has near-zero training error. Why is it still bad?**

- A) It is too slow
- B) It memorised the noise and fails on new data
- C) It has too few parameters

**4. Why are GPUs so useful for neural networks?**

- A) They have more memory for images
- B) A layer is a big matrix multiplication: millions of independent multiply-adds run in parallel
- C) They make the maths exact

## Think about it

**Open question 1.** The digit network was trained only on these neat 8×8 digits. What could go wrong if we used it on photos of handwriting from your phone?

---

## Answers (presenters)

1. **B) 46** · 36 weights + 10 biases = 46.
2. **B) The numbers in the weight matrices and biases**
3. **B) It memorised the noise and fails on new data** · What matters is the error on data the model has never seen.
4. **B) A layer is a big matrix multiplication: millions of independent multiply-adds run in parallel**

**Open question 1:** Distribution shift: the new data (resolution, lighting, style) differs from the training data, so accuracy can collapse. A model is only as good as the data it learned from.
