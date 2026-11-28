# Source: ChatGPT conversation "Build GPT From Scratch"

Extracted 2026-11-28 from https://chatgpt.com/c/6b04a07b-3f20-83ea-888c-894a0d4909c2
Based on Andrej Karpathy, "Let's build GPT: from scratch, in code, spelled out" (https://youtu.be/kCc8FmEb1nY).
Dataset throughout: Tiny Shakespeare (character-level), PyTorch.
Chosen depth: "deep mathematics" + "concept and implementation together".

Note: the Milestone 02 (bigram) request has **no ChatGPT answer** in the conversation.
Its content below is reconstructed from the overview and the M01/M03 references.

---

## Overview: the GPT construction map
GPT = Generative Pre-trained Transformer. Objective: autoregressive language modelling
P(x1..xT) = prod_t P(x_t | x_<t)  ->  "given previous tokens, predict the next one".

Progression (with video timestamps):
1. Data and vocabulary (tokenization)
2. Training data pipeline (context windows, x/y shifted by one, batches, train/val split)
3. Baseline: bigram LM (22:11)
4. Context aggregation (42:13)
5. Self-attention (1:02:00)
6. Multi-head attention
7. Transformer block (1:19:11)
8. GPT architecture
9. Training and generation
10. From GPT to ChatGPT (pretraining, SFT, preference alignment)

Five lenses for every block: Concept · Mathematics · Implementation · Experiments · Engineering.
Emphasis on tracking tensor shapes (B, T, C, V).

Proposed repo layout: `src/data/{tokenizer,dataset}.py`, `src/models/{bigram,attention,transformer,gpt}.py`,
`src/training/`, `src/generation/sampler.py`, `tests/`, `notebooks/01..04`.

---

## Milestone 01: Language representation
Question: how do we turn text into a mathematical object a network can learn from?
- Pipeline: Text -> Tokens -> Integer IDs -> Embedding vectors (four distinct stages).
- Token types: character / word / subword. Word-level has the OOV problem ("PyTorch" unseen);
  character-level has a tiny vocab but long sequences; subword balances both.
- CharTokenizer: `chars = sorted(set(text))`, `stoi`, `itos`, encode/decode.
  Example "banana" -> vocab [a,b,n], encoded [1,0,2,0,2,0].
- Invariant: decode(encode(x)) == x.
- IDs are categorical: feeding them to a linear layer invents fake ordering (a=0,b=1,c=2 -> 0,2,4).
- One-hot vectors e_i in R^V, orthogonal, but huge for V=50,000.
- Embedding matrix E in R^{V x d}: lookup == one-hot times E (v_i = e_i^T E). Learnable lookup table.
- nn.Embedding shapes: (T,) -> (T,d); (B,T) -> (B,T,d).
- Tiny Shakespeare exploration: size, unique chars, character frequency bar chart.
- Data as torch.long tensor, 90/10 chronological train/val split.
- Context window: x = (x1..xT), y = (x2..xT+1). `get_batch(data, batch_size, block_size)` -> (B,T) each.
- Experiment: context length 2/8/16/32; attention cost O(T^2).
- Vocab size drives output layer size (V*d params); tokenization trade-off table.
- Unicode normalization caveat (NFC).
- Tests: roundtrip, determinism, unique chars, vocab size.
- Exercises: vocab of "abacabad"; roundtrip on whole dataset; derive x/y for "ABCDEFG" with T=4;
  shapes for B=32,T=64,V=65,d=128; unknown-character policy.

## Milestone 02: Bigram language model (reconstructed, no answer in chat)
Token ID -> Embedding -> Logits -> Softmax probabilities -> Cross-entropy loss.
- P(x_{t+1} | x_t): only the previous token is used.
- Embedding table of size V x V gives logits directly.
- Softmax, cross-entropy, compare to a frequency-count (statistical) bigram model.
- Train with AdamW, `estimate_loss` on train/val, generate text by sampling.
- Expected initial loss ~ -ln(1/65) ≈ 4.17; trained bigram ≈ 2.5.

## Milestone 03: Context aggregation
Question: how can a token gather information from all preceding tokens?
- Cumulative average h_t = (1/t) sum_{i<=t} e_i (on embeddings, not IDs).
- Matrix trick: A = tril(ones(T,T)) row-normalized; H = A X. Lower triangular = causal; rows sum to 1.
- Naive loop vs `A @ x`; batched broadcasting (T,T) @ (B,T,C) -> (B,T,C).
- Weighted aggregation h_t = sum alpha_ti e_i with alpha >= 0, sum = 1.
- Three approaches: uniform / fixed learned (softmax of trainable scores + mask) / input-dependent (-> attention).
- `FixedWeightedAggregation` module (masked_fill with -inf, softmax).
- Q/K/V intuition; Attention = softmax(QK^T / sqrt(d_k) + M) V.
- `ContextAverageLanguageModel`: embedding -> causal average -> linear -> CE.
- Experiments: causality test (changing future tokens leaves earlier logits unchanged);
  averaging is permutation-invariant (loses order -> need positions); compare the three aggregations.

## Milestone 04: Self-attention (single head)
- Problem: averaging weights all tokens equally ("The animal didn't cross the street because it was too tired").
- q_t = x_t W_Q, k_t = x_t W_K, v_t = x_t W_V (trainable).
- Scores S = Q K^T: (T x d_k)(d_k x T) = T x T.
- Why / sqrt(d_k): Var(q·k) ≈ d_k for unit-variance components; scaling restores ≈1, avoids saturated softmax.
- Softmax per row; H = A V.
- Causal mask M with -inf above diagonal; exp(-inf) = 0.
- Single head in PyTorch, shape table: x (B,T,C) -> q,k,v (B,T,C) -> q@k^T (B,T,T) -> weights@v (B,T,C).
- Tests: shapes, causality (modify future, earlier outputs unchanged), weights sum to 1, gradient flow.
- Positional embeddings: x_t = E_token[i_t] + E_pos[t] (attention alone ignores order).
- Experiment: bigram vs context-average vs single-head attention on Tiny Shakespeare; record
  train/val loss, perplexity PP = e^{L_val}, params, time, samples.
- Caveat: attention weights are not explanations.

## Milestone 05: Multi-head attention
- Several independent Q/K/V projections in parallel; MultiHead = Concat(head_1..head_H) W_O.
- d_head = C / H (e.g. C=128, H=4 -> 32). Concat restores C.
- Efficient: one Linear C -> 3C, split, reshape (B,T,C) -> (B,T,H,d) -> (B,H,T,d); scores (B,H,T,T);
  mask broadcasts across batch and heads.
- Visualize per-head attention matrices; specialization emerges, it is not assigned.
- Experiment: C=64 with H = 1, 2, 4, 8 (d_head 64/32/16/8).
- Shape preservation (B,T,C) -> (B,T,C) enables residual stacking.

## Milestone 06: Transformer block and stacked GPT
- Pre-LN block: Z = X + MHA(LN1(X)); Y = Z + FFN(LN2(Z)).
- Residuals: y = x + F(x); d x_{l+1}/d x_l = I + dF/dx (gradient highway).
- LayerNorm over the feature dim C per token (vs BatchNorm across the batch); gamma, beta, eps.
- FFN: Linear(C,4C) -> GELU -> Linear(4C,C) -> Dropout; position-wise.
  "Attention = communication between tokens; FFN = computation within each token."
- Without non-linearity, W2(W1 x) = (W2 W1) x collapses.
- GPTLanguageModel(vocab_size, embedding_dim=128, num_heads=4, num_layers=4, block_size=128, dropout=0.1),
  final LayerNorm, LM head, weight tying.
- Config example: lr 3e-4, dropout 0.1, max_iters 10000, eval_interval 500.
- Experiments: depth 1/2/4/6; FFN width C/2C/4C; remove residuals; Pre-LN vs Post-LN.
- Params per block ≈ 12C^2 + 4C -> C=128: 197,120; 4 blocks ≈ 788,480.

## Milestone 07 (announced, not yet written): Training GPT
Autoregressive training, cross-entropy + perplexity, AdamW + weight decay, LR warmup/schedules,
gradient clipping, train/val pipelines, temperature and top-k sampling, checkpointing, reproducibility.
