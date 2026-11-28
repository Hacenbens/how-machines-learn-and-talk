# How does the machine learn and talk?

> A 3 h 30 hands-on workshop that goes from hand-written rules to a GPT you train yourself.
> By **UMC Bot** × **House of AI** (University of Constantine 2) · English · for general students, no advanced maths needed.

Presented by **Zerbita Mehdi Bidjed** and **Bensaad Elhacen**.

---

## Contents

- [The journey at a glance](#the-journey-at-a-glance)
- [How each milestone is organised](#how-each-milestone-is-organised)
- [Schedule](#schedule)
- **Part I · How the machine learns**
  - [00 · Opening](#00--opening)
  - [L1 · From rules to learning](#l1--from-rules-to-learning)
  - [L2 · One neuron and gradient descent](#l2--one-neuron-and-gradient-descent)
  - [L3 · Neural networks](#l3--neural-networks)
- **Part II · How the machine talks**
  - [T1 · Text becomes numbers](#t1--text-becomes-numbers)
  - [T2 · The bigram model](#t2--the-bigram-model)
  - [T3 · From context to attention](#t3--from-context-to-attention)
  - [T4 · Mini-GPT](#t4--mini-gpt)
  - [99 · From mini-GPT to ChatGPT, and debate](#99--from-mini-gpt-to-chatgpt-and-debate)
- [How to run the notebooks](#how-to-run-the-notebooks)
- [What's in this folder](#whats-in-this-folder)
- [Going further](#going-further)
- [Credits](#credits)

---

## The journey at a glance

The whole workshop rests on one idea: **one learning engine** (predict → measure the error → adjust → repeat).
Part I builds that engine on numbers. Part II uses *the same engine* on text, until the machine talks.

```mermaid
flowchart LR
    subgraph P1["Part I · How the machine LEARNS"]
        direction TB
        L1["L1 · Rules → learning<br/><i>let the data write the rules</i>"]
        L2["L2 · One neuron<br/><i>gradient descent, backprop</i>"]
        L3["L3 · Neural networks<br/><i>layers, XOR, digits</i>"]
        L1 --> L2 --> L3
    end
    subgraph P2["Part II · How the machine TALKS"]
        direction TB
        T1["T1 · Text → numbers<br/><i>tokens, embeddings</i>"]
        T2["T2 · Bigram model<br/><i>first text generator</i>"]
        T3["T3 · Attention<br/><i>tokens talk to the past</i>"]
        T4["T4 · Mini-GPT<br/><i>Transformer blocks</i>"]
        T1 --> T2 --> T3 --> T4
    end
    O(["00 · Opening"]) --> P1
    P1 -- "☕ break" --> P2
    P2 --> W(["99 · ChatGPT, limits, debate"])
```

The same loop drives every model in the workshop, from one neuron to the mini-GPT:

```mermaid
flowchart LR
    A["1 · Predict<br/>model computes an output"] --> B["2 · Measure<br/>loss = one error number"]
    B --> C["3 · Adjust<br/>backpropagation updates the weights"]
    C --> D["4 · Repeat<br/>thousands of times"]
    D --> A
```

The validation loss along Part II (lower is better, measured in the notebooks):

| Model | Context it sees | Validation loss |
|---|---|---|
| Random guessing | nothing | 4.17 |
| Bigram (T2) | 1 character | ≈ 2.45 |
| One attention head (T3) | 32 characters | ≈ 2.36 |
| Mini-GPT (T4) | 128 characters | ≈ 1.87 on CPU · ≈ 1.7 expected on GPU |

---

## How each milestone is organised

Every milestone has its own folder in [`milestones/`](milestones/) with up to three components:

| | Component | File | Use it to… |
|---|---|---|---|
| 📊 | **Chapter deck** | `<code>_deck.pptx` | present the theory for that milestone only |
| 💻 | **Notebook** | `<code>_notebook.ipynb` | do the hands-on part in Google Colab. Clickable checkpoint quizzes are at the end |
| ❓ | **Questions sheet** | `<code>_questions.md` | review the quiz and think about the open questions. Answers are at the bottom: try first! |

Inside the notebooks: ▶️ **Run** = just execute the cell · 🔧 **Try it** = change a number and re-run · ✅ **Checkpoint** = quiz.

---

## Schedule

| Time | Milestone | Duration |
|---|---|---|
| 0:00 | [00 · Opening](#00--opening) | 8 min |
| 0:08 | [L1 · From rules to learning](#l1--from-rules-to-learning) | 20 min |
| 0:28 | [L2 · One neuron and gradient descent](#l2--one-neuron-and-gradient-descent) | 30 min |
| 0:58 | [L3 · Neural networks](#l3--neural-networks) | 22 min |
| 1:20 | ☕ Break | 10 min |
| 1:30 | [T1 · Text becomes numbers](#t1--text-becomes-numbers) | 25 min |
| 1:55 | [T2 · The bigram model](#t2--the-bigram-model) | 25 min |
| 2:20 | [T3 · From context to attention](#t3--from-context-to-attention) | 30 min |
| 2:50 | [T4 · Mini-GPT](#t4--mini-gpt) | 25 min |
| 3:15 | [99 · From mini-GPT to ChatGPT, and debate](#99--from-mini-gpt-to-chatgpt-and-debate) | 15 min |


---

# Part I · How the machine learns

## 00 · Opening

📁 [`milestones/00_opening/`](milestones/00_opening/) · ⏱️ 8 min · 📊 [Deck](milestones/00_opening/00_deck.pptx)

Welcome, the hosts and the speakers, the roadmap of the afternoon, and the six goals: tell AI, ML and DL apart; know the three
ways to learn; understand the artificial neuron; see how a network learns; see how an LLM works; know where AI fails.

**Before we start:** open [Google Colab](https://colab.research.google.com) and sign in with a Google account, so you're ready for the first notebook.

<sub>Next → [L1 · From rules to learning](#l1--from-rules-to-learning)</sub>

---

## L1 · From rules to learning

📁 [`milestones/01_L1_rules_to_learning/`](milestones/01_L1_rules_to_learning/) · ⏱️ 20 min ·
📊 [Deck](milestones/01_L1_rules_to_learning/L1_deck.pptx) ·
💻 [Notebook](milestones/01_L1_rules_to_learning/L1_notebook.ipynb) ·
❓ [Questions](milestones/01_L1_rules_to_learning/L1_questions.md)

For decades, AI meant **rules written by hand**: ELIZA, expert systems, Deep Blue. It works in narrow domains, then
collapses: try writing the rules for "cat". Machine learning flips the idea: we give **examples with answers**, and the
machine produces the rules.

```mermaid
flowchart LR
    subgraph Classic["Classic programming"]
        R1[Rules] --> C1((Computer))
        D1[Data] --> C1
        C1 --> A1[Answers]
    end
    subgraph ML["Machine learning"]
        D2[Data] --> C2((Computer))
        A2[Answers] --> C2
        C2 --> R2["Rules = the model"]
    end
```

**In the notebook** you fool a hand-written spam filter with one changed letter, then train a filter that learns its own word
weights from 20 labelled emails, and add new spam to watch it update.

**You will be able to:** explain why rules break down · say where a model's "knowledge" lives (in its weights) ·
tell supervised, unsupervised and reinforcement learning apart.

<sub>← [00 · Opening](#00--opening) · Next → [L2 · One neuron and gradient descent](#l2--one-neuron-and-gradient-descent)</sub>

---

## L2 · One neuron and gradient descent

📁 [`milestones/02_L2_neuron_and_gradient_descent/`](milestones/02_L2_neuron_and_gradient_descent/) · ⏱️ 30 min ·
📊 [Deck](milestones/02_L2_neuron_and_gradient_descent/L2_deck.pptx) ·
💻 [Notebook](milestones/02_L2_neuron_and_gradient_descent/L2_notebook.ipynb) ·
❓ [Questions](milestones/02_L2_neuron_and_gradient_descent/L2_questions.md)

The heart of all machine learning, with real numbers. A model is a function with knobs (weights). The **loss** says how wrong it
is, **gradient descent** turns the knobs downhill, and **backpropagation** works out each knob's share of the blame with the chain rule.

```mermaid
flowchart LR
    x1["x₁"] -- "× w₁" --> S(("Σ + b"))
    x2["x₂"] -- "× w₂" --> S
    x3["x₃"] -- "× w₃" --> S
    S --> F["f(z)<br/>activation"] --> a["output a"]
```

**In the notebook** you fit a line to house prices; compare learning rates (0.01 crawls, 0.1 converges, 1.1 explodes);
compute the "go to the beach?" neuron; run one backpropagation step by hand (loss 0.0362 → 0.0309); and watch a single
neuron learn AND and OR but fail on **XOR**.

**You will be able to:** describe the four-step learning loop · explain what the learning rate does · read
`w ← w − η · ∂L/∂w` · explain why one neuron only draws one straight line.

<sub>← [L1](#l1--from-rules-to-learning) · Next → [L3 · Neural networks](#l3--neural-networks)</sub>

---

## L3 · Neural networks

📁 [`milestones/03_L3_neural_networks/`](milestones/03_L3_neural_networks/) · ⏱️ 22 min ·
📊 [Deck](milestones/03_L3_neural_networks/L3_deck.pptx) ·
💻 [Notebook](milestones/03_L3_neural_networks/L3_notebook.ipynb) ·
❓ [Questions](milestones/03_L3_neural_networks/L3_questions.md)

Stack neurons into layers and the straight-line limit disappears. A layer is a **matrix multiplication**
(`h = f(W·x + b)`), which is why GPUs matter. Depth builds a hierarchy of features nobody programs. More parameters
also means the risk of **memorising instead of learning**.

```mermaid
flowchart LR
    i1((x1)) & i2((x2)) & i3((x3)) --> h1((h1)) & h2((h2)) & h3((h3)) & h4((h4))
    h1 & h2 & h3 & h4 --> o1((y1)) & o2((y2))
```

**In the notebook** you solve XOR with a 2-4-1 network trained by backpropagation and see its curved decision boundary; count
parameters (a 3-4-4-2 network has 46); train a network that reads 8×8 handwritten digits (≈97% on unseen images); and compare
underfit, good fit and overfit curves.

**You will be able to:** count a network's parameters · explain what training changes (only W and b) · recognise overfitting and
distribution shift.

The chapter deck ends on the **☕ break** slide.

<sub>← [L2](#l2--one-neuron-and-gradient-descent) · Next → [T1 · Text becomes numbers](#t1--text-becomes-numbers)</sub>

---

# Part II · How the machine talks

Part II follows the milestones of the "Build GPT From Scratch" study (based on Andrej Karpathy's *Let's build GPT*), summarised in
[`sources/chatgpt_build_gpt_from_scratch_summary.md`](sources/chatgpt_build_gpt_from_scratch_summary.md).
Every notebook trains on **Tiny Shakespeare**, about one million characters, downloaded automatically on first run.

What we build, piece by piece:

```mermaid
flowchart LR
    A["Text"] -->|"T1 tokenizer"| B["Token IDs"]
    B -->|"T1 embeddings"| C["Vectors"]
    C -->|"T3 attention<br/>T4 Transformer blocks"| D["Context-aware vectors"]
    D -->|"T2 logits + softmax"| E["Next-token<br/>probabilities"]
    E -->|"T2 sampling"| F["Generated text"]
    F -. "append & repeat" .-> B
```

## T1 · Text becomes numbers

📁 [`milestones/04_T1_text_becomes_numbers/`](milestones/04_T1_text_becomes_numbers/) · ⏱️ 25 min ·
📊 [Deck](milestones/04_T1_text_becomes_numbers/T1_deck.pptx) ·
💻 [Notebook](milestones/04_T1_text_becomes_numbers/T1_notebook.ipynb) ·
❓ [Questions](milestones/04_T1_text_becomes_numbers/T1_questions.md)

A network only computes with numbers. This milestone, which also opens Part II, covers the four stages
**text → tokens → IDs → vectors**, and the trick that turns any text into free training examples: the target is the input
**shifted by one**.

```mermaid
flowchart LR
    T["'Hello'"] --> K["H · e · l · l · o"] --> I["20 43 50 50 53"] --> V["[0.12, −0.80, …] × 5"]
```

**In the notebook** you build a character tokenizer (65 symbols); encode your name; compare with GPT-4's sub-word tokenizer
(why LLMs can't count the r's in *strawberry*); look up embeddings; and build `(input → target)` batches of shape `(B, T)`.

**You will be able to:** explain characters vs words vs sub-words · say why IDs become embedding vectors · build next-token
training examples.

<sub>← [L3](#l3--neural-networks) · Next → [T2 · The bigram model](#t2--the-bigram-model)</sub>

---

## T2 · The bigram model

📁 [`milestones/05_T2_bigram_model/`](milestones/05_T2_bigram_model/) · ⏱️ 25 min ·
📊 [Deck](milestones/05_T2_bigram_model/T2_deck.pptx) ·
💻 [Notebook](milestones/05_T2_bigram_model/T2_notebook.ipynb) ·
❓ [Questions](milestones/05_T2_bigram_model/T2_questions.md)

The simplest language model looks at **one character** and predicts the next. We first learn it by **counting** pairs, then
by **gradient descent** (the L2 engine), and both land on the same answer. It's also our first machine that talks.

```mermaid
flowchart LR
    P["Predict<br/>probabilities"] --> S["Sample<br/>one token"] --> A["Append<br/>to the text"] --> R["Repeat"] --> P
```

**In the notebook** you build the 65×65 table of character pairs (after *q* comes *u* 91% of the time); generate
Shakespeare-flavoured gibberish; read a loss (random = **4.17**, bigram ≈ **2.45**); and train the same model with PyTorch.

**You will be able to:** explain logits, softmax and cross-entropy · read a loss value · describe how text is generated.

<sub>← [T1](#t1--text-becomes-numbers) · Next → [T3 · From context to attention](#t3--from-context-to-attention)</sub>

---

## T3 · From context to attention

📁 [`milestones/06_T3_context_to_attention/`](milestones/06_T3_context_to_attention/) · ⏱️ 30 min ·
📊 [Deck](milestones/06_T3_context_to_attention/T3_deck.pptx) ·
💻 [Notebook](milestones/06_T3_context_to_attention/T3_notebook.ipynb) ·
❓ [Questions](milestones/06_T3_context_to_attention/T3_questions.md)

One character of memory is not enough: *"To be, or not to b…"*. Tokens must exchange information, **but only with the past**.
We first average the past with one matrix multiplication, hide the future with a **causal mask**, then let every token
**choose whom to listen to** with Query, Key and Value.

```mermaid
flowchart LR
    X["token vectors x"] --> Q["Query<br/>what am I looking for?"]
    X --> K["Key<br/>what do I contain?"]
    X --> V["Value<br/>what do I pass on?"]
    Q --> S["scores = Q·Kᵀ / √d"]
    K --> S
    S --> M["+ causal mask<br/>(future = −∞)"] --> SM["softmax<br/>rows sum to 1"]
    SM --> O["weights · V"]
    V --> O
```

**In the notebook** you check the averaging matrix trick; compute attention step by step and plot it; see why we divide by √d;
train a one-head model that beats the bigram (≈ **2.36** vs ≈ **2.48**); look at its attention heatmap; and prove it never
peeks at the future.

**You will be able to:** explain the causal mask · say what Query, Key and Value mean · explain why position embeddings are needed.

<sub>← [T2](#t2--the-bigram-model) · Next → [T4 · Mini-GPT](#t4--mini-gpt)</sub>

---

## T4 · Mini-GPT

📁 [`milestones/07_T4_mini_gpt/`](milestones/07_T4_mini_gpt/) · ⏱️ 25–30 min ·
📊 [Deck](milestones/07_T4_mini_gpt/T4_deck.pptx) ·
💻 [Notebook](milestones/07_T4_mini_gpt/T4_notebook.ipynb) ·
❓ [Questions](milestones/07_T4_mini_gpt/T4_questions.md)

The full GPT recipe:
- several attention heads in parallel;
- a feed-forward network so each token can "think";
- residual connections and LayerNorm, so deep stacks train well.

Stack the blocks, train for a few minutes on a GPU, and the model writes recognisable pseudo-Shakespeare.

```mermaid
flowchart TB
    IN["Token IDs (B, T)"] --> EMB["Token embedding + position embedding"]
    EMB --> BLK
    subgraph BLK["Transformer block × N"]
        direction TB
        LN1["LayerNorm"] --> MHA["Multi-head attention<br/><i>communicate</i>"] --> R1(("+ x"))
        R1 --> LN2["LayerNorm"] --> FF["Feed-forward<br/><i>compute</i>"] --> R2(("+ x"))
    end
    BLK --> LNF["Final LayerNorm"] --> HEAD["Linear → 65 scores"] --> SOFT["Softmax → next-token probabilities"]
```

**In the notebook** (switch Colab to a **T4 GPU** first) you define the model (about 2.7 M parameters on GPU); train it and
watch the loss fall far below the bigram; prompt it with `ROMEO:`; play with **temperature** (0.3 safe → 1.8 chaotic); and look
inside each attention head.

**You will be able to:** name the parts of a Transformer block and their roles · explain residual connections · choose a
temperature · explain what separates our model from ChatGPT.

<sub>← [T3](#t3--from-context-to-attention) · Next → [99 · Wrap-up and debate](#99--from-mini-gpt-to-chatgpt-and-debate)</sub>

---

## 99 · From mini-GPT to ChatGPT, and debate

📁 [`milestones/08_wrap_up_and_debate/`](milestones/08_wrap_up_and_debate/) · ⏱️ 15–20 min ·
📊 [Deck](milestones/08_wrap_up_and_debate/99_deck.pptx) ·
❓ [Debate prompts](milestones/08_wrap_up_and_debate/99_questions.md)

What we trained is **step 1 of 3**. Scale, alignment and limits, then an open debate.

```mermaid
flowchart LR
    PT["1 · Pre-training<br/>predict the next token<br/>on huge amounts of text<br/><b>← what we did</b>"] --> SFT["2 · Supervised fine-tuning<br/>example conversations<br/>written by people"] --> RL["3 · Preference tuning (RLHF)<br/>people rank answers"]
```

Topics: our 2.7 M-parameter model vs GPT-3's 175 B; hallucination, context window, knowledge cutoff and bias, each one seen in
our own model; and the one-sentence summary: **an LLM is a neural network, trained by gradient descent, to predict the next token.**

The debate prompts are in the [questions sheet](milestones/08_wrap_up_and_debate/99_questions.md). Come with your own opinion:
*Does an LLM understand, or only predict?* · *Who is responsible when AI is wrong?* · *Which jobs change first?* ·
*How do we study with AI without losing the learning?*

<sub>← [T4](#t4--mini-gpt) · Back to [Contents](#contents)</sub>

---

## How to run the notebooks

1. Open [Google Colab](https://colab.research.google.com) → **File → Upload notebook**, and pick a `*_notebook.ipynb` file.
   If the repository is on GitHub, open `https://colab.research.google.com/github/<user>/<repo>/blob/main/milestones/<folder>/<code>_notebook.ipynb` instead.
2. Run the **Setup** cell first, then each cell in order with **Shift + Enter**.
3. For **T4**, choose **Runtime → Change runtime type → T4 GPU** before running. It also works on CPU, with a smaller model.
4. The T notebooks need internet on first run to download Tiny Shakespeare (1 MB). The T1 tokenizer comparison installs `tiktoken`.

Everything else (`torch`, `numpy`, `matplotlib`, `scikit-learn`) is already in Colab.

---

## What's in this folder

```
BuildingLlmFromScratch/
├── README.md                 ← you are here
└── milestones/               ← everything you need, one folder per step
    ├── 00_opening/
    ├── 01_L1_rules_to_learning/          L1_deck.pptx · L1_notebook.ipynb · L1_questions.md
    ├── 02_L2_neuron_and_gradient_descent/
    ├── 03_L3_neural_networks/
    ├── 04_T1_text_becomes_numbers/
    ├── 05_T2_bigram_model/
    ├── 06_T3_context_to_attention/
    ├── 07_T4_mini_gpt/
    └── 08_wrap_up_and_debate/
```

The other folders (`build/`, `facilitator/`, `sources/`) are for the organisers. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Going further

- 🎥 Andrej Karpathy, [*Let's build GPT: from scratch, in code, spelled out*](https://youtu.be/kCc8FmEb1nY): the 2-hour video
  that Part II follows, step by step.
- 🔁 Re-run any notebook at home: change the 🔧 numbers, train T4 longer, or give it a bigger model (`n_layer`, `n_embd`)
  and compare the loss.
- 📝 Did one of the questions stump you? Each questions sheet ends with the answers and short explanations.

---

## Credits

- Part II follows Andrej Karpathy, [*Let's build GPT: from scratch, in code, spelled out*](https://youtu.be/kCc8FmEb1nY).
- Dataset: [Tiny Shakespeare](https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt), from Karpathy's char-rnn.
- Hosted by the House of AI (Artificial Intelligence House, University of Constantine 2) · presented by UMC Bot.
