"""Builds the Part II notebooks: How the machine TALKS (T1..T4).

Follows the ChatGPT "Build GPT From Scratch" milestones (Karpathy's progression):
T1 = M01 language representation, T2 = M02 bigram, T3 = M03 + M04 context -> attention,
T4 = M05 + M06 (+ M07 generation) multi-head attention, transformer block, mini-GPT.
"""
from nb_utils import NB, header, QUIZ_HELPER
from answer_key import KEY
from milestones import notebook_path

OUT = "../notebooks"

DATA_SETUP = '''
import os, urllib.request
import torch
import torch.nn as nn
import torch.nn.functional as F
import matplotlib.pyplot as plt

torch.manual_seed(1337)
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Running on:", device)

# Tiny Shakespeare: ~1 million characters of Shakespeare's plays
URL = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
if not os.path.exists("input.txt"):
    urllib.request.urlretrieve(URL, "input.txt")
text = open("input.txt", encoding="utf-8").read()

# Character-level tokenizer (built step by step in notebook T1)
chars = sorted(set(text))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}
encode = lambda s: [stoi[c] for c in s]
decode = lambda ids: "".join(itos[i] for i in ids)

data = torch.tensor(encode(text), dtype=torch.long)
n = int(0.9 * len(data))
train_data, val_data = data[:n], data[n:]

def get_batch(split, batch_size, block_size):
    d = train_data if split == "train" else val_data
    ix = torch.randint(len(d) - block_size - 1, (batch_size,))
    x = torch.stack([d[i:i + block_size] for i in ix])
    y = torch.stack([d[i + 1:i + block_size + 1] for i in ix])
    return x.to(device), y.to(device)

print(f"{len(text):,} characters · vocabulary of {vocab_size} symbols")
'''.strip()


def setup(nb, extra=""):
    nb.code(DATA_SETUP + ("\n\n" + extra if extra else "") + "\n\n" + QUIZ_HELPER + "\n\nprint('Ready ✅')")


def openq(nb, nbname, q, answer):
    nb.open_q(q, answer)
    KEY.add_open(nbname, q, answer)


def quiz(nb, nbname, q, opts, a, explain=""):
    nb.quiz(q, opts, a, explain)
    KEY.add(nbname, q, opts, a, explain)


# =====================================================================
# T1 · Text becomes numbers   (Milestone 01)
# =====================================================================
def build_T1():
    N = "T1"
    nb = NB()
    header(nb, "T1", "Text becomes numbers",
           "Tokens, IDs, embeddings and training examples", 25,
           ["Build a tokenizer that turns text into numbers and back",
            "Compare characters with the sub-word tokens real LLMs use",
            "Explain why token IDs become vectors (embeddings)",
            "Build the (input → next character) examples a language model learns from"],
           "`T1_deck.pptx` (same folder)")
    nb.code("import os, urllib.request\nimport torch\nimport torch.nn as nn\nimport matplotlib.pyplot as plt\n"
            "from collections import Counter\ntorch.manual_seed(1337)\n\n" + QUIZ_HELPER + "\n\nprint('Ready ✅')")

    nb.md("""
    ## 1 · Our dataset: Tiny Shakespeare
    About one million characters of Shakespeare. This is *all* our language model will ever read.
    """)
    nb.code('''
    URL = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
    if not os.path.exists("input.txt"):
        urllib.request.urlretrieve(URL, "input.txt")
    text = open("input.txt", encoding="utf-8").read()

    print(f"Length: {len(text):,} characters\\n")
    print(text[:400])
    ''')

    nb.md("""
    ## 2 · Tokenization: cutting text into pieces
    A neural network only computes with numbers. Step one: decide what a **token** is.
    Here, as in Karpathy's video, **one token = one character**.

    The **vocabulary** is the list of every possible token.
    """)
    nb.code('''
    chars = sorted(set(text))
    vocab_size = len(chars)
    print("Vocabulary size:", vocab_size)
    print("".join(chars))
    ''')
    nb.code('''
    counts = Counter(text)
    top = counts.most_common(20)
    plt.figure(figsize=(12, 3))
    plt.bar([repr(c)[1:-1] for c, _ in top], [n for _, n in top])
    plt.title("The 20 most frequent characters ('\\\\n' is a new line)"); plt.show()
    ''')

    nb.md("""
    ## 3 · Encoder and decoder
    We give every character a number (its **ID**): `stoi` = *string to integer*, `itos` = *integer to string*.
    """)
    nb.code('''
    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for i, ch in enumerate(chars)}

    def encode(s):
        return [stoi[c] for c in s]

    def decode(ids):
        return "".join(itos[i] for i in ids)

    ids = encode("Hello there")
    print(ids)
    print(decode(ids))
    print("Round trip OK:", decode(encode(text)) == text)
    ''')
    nb.code('''
    # 🔧 Try it: encode your own name
    print(encode("Constantine"))
    ''')
    nb.code('''
    # What if a character was never seen in Shakespeare?
    try:
        encode("Learning is fun 🤖")
    except KeyError as e:
        print("Unknown character:", e, "→ our tokenizer can only handle its 65 symbols")
    ''')

    nb.md("""
    ## 4 · How real LLMs tokenize: sub-words
    GPT models don't use characters or whole words. They use **sub-word** pieces learned from data
    (a ~100,000-token vocabulary). Let's look at the tokenizer used by GPT-4.

    *(If the install fails, skip this cell. Nothing else depends on it.)*
    """)
    nb.code('''
    try:
        import tiktoken
    except ImportError:
        %pip install -q tiktoken
        import tiktoken

    enc = tiktoken.get_encoding("cl100k_base")
    for sentence in ["Learning is fun", "How does the machine learn and talk?",
                     "Constantine", "strawberry", "anticonstitutionnellement"]:
        toks = enc.encode(sentence)
        print(f"{sentence!r:40} {len(toks):2d} tokens → {[enc.decode([t]) for t in toks]}")
    print("\\nGPT-4 vocabulary size:", enc.n_vocab)
    ''')
    nb.md("""
    | Tokens are… | Vocabulary | Sequence length | Problem |
    |---|---|---|---|
    | characters | tiny (65) | very long | slow, must learn spelling |
    | words | huge | short | unknown words ("PyTorch"?) |
    | **sub-words** | ~100k | medium | the practical compromise |

    💡 Notice `strawberry`: the model sees a few chunks, **not letters**. That is why LLMs are bad at counting letters!
    """)

    nb.md("""
    ## 5 · From IDs to vectors: embeddings
    An ID is just a label: `'e' = 43` is not "bigger" than `'a' = 39`.
    So each ID is used to **look up a row** in a table of learnable numbers: the **embedding** table.
    """)
    nb.code('''
    embedding = nn.Embedding(vocab_size, 8)   # 65 rows, 8 numbers per token
    print("Embedding table shape:", tuple(embedding.weight.shape))

    ids = torch.tensor(encode("hello"))
    vectors = embedding(ids)
    print("IDs:", ids.tolist())
    print("Vectors shape:", tuple(vectors.shape), "→ 5 tokens × 8 numbers")
    print(vectors.detach().round(decimals=2))
    ''')
    nb.code('''
    # An embedding lookup is the same as multiplying a one-hot vector by the table
    i = stoi["h"]
    one_hot = torch.zeros(vocab_size); one_hot[i] = 1
    print(torch.allclose(one_hot @ embedding.weight, embedding.weight[i]))
    ''')
    nb.md("""
    Right now these numbers are random. **Training will move them** so that useful tokens end up with useful vectors,
    which is the "meaning as position in space" picture from Part I.

    ## 6 · Training examples: predict the next character
    We encode the whole book, keep 90% for training and 10% to check the model on text it never saw.
    """)
    nb.code('''
    data = torch.tensor(encode(text), dtype=torch.long)
    n = int(0.9 * len(data))
    train_data, val_data = data[:n], data[n:]
    print("train:", len(train_data), "tokens · validation:", len(val_data), "tokens")
    print(data[:20])
    ''')
    nb.md("A chunk of `block_size + 1` characters hides **`block_size` training examples**, one per position:")
    nb.code('''
    block_size = 8
    x = train_data[:block_size]
    y = train_data[1:block_size + 1]
    for t in range(block_size):
        context, target = x[:t + 1], y[t]
        print(f"when the input is {decode(context.tolist())!r:14} the target is {decode([target.item()])!r}")
    ''')
    nb.md("The target `y` is just the input `x` **shifted by one**. The text provides its own answers: this is **self-supervised learning**.")
    nb.code('''
    def get_batch(split, batch_size=4, block_size=8):
        d = train_data if split == "train" else val_data
        ix = torch.randint(len(d) - block_size - 1, (batch_size,))
        x = torch.stack([d[i:i + block_size] for i in ix])
        y = torch.stack([d[i + 1:i + block_size + 1] for i in ix])
        return x, y

    xb, yb = get_batch("train")
    print("inputs  x:", tuple(xb.shape)); print(xb)
    print("targets y:", tuple(yb.shape)); print(yb)
    for row in range(2):
        print(repr(decode(xb[row].tolist())), "→", repr(decode(yb[row].tolist())))
    ''')
    nb.md("🔧 **Try it:** set `block_size = 32` above. How many examples does one chunk hide now? (Longer context = more history, but attention costs grow like `block_size²`.)")

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "With a character tokenizer, what is the vocabulary of the word 'banana'?",
         ["6 tokens: b, a, n, a, n, a", "3 tokens: a, b, n", "1 token: banana"], 1,
         "The vocabulary is the set of unique symbols.")
    quiz(nb, N, "Why don't LLMs use one token per whole word?",
         ["Words are too short", "Any word never seen in training would be unknown, and the vocabulary would be huge",
          "Computers cannot store words"], 1)
    quiz(nb, N, "Input x = 'hell'. What is the target y?",
         ["'ello'", "'hell'", "'o'"], 0, "Same text shifted by one position: every position predicts the next character.")
    quiz(nb, N, "Why do we turn token IDs into embedding vectors instead of using the IDs as numbers?",
         ["IDs are labels: ID 43 is not 'more' than ID 39. Learned vectors can carry meaning",
          "Vectors use less memory", "IDs are too large"], 0)
    quiz(nb, N, "A batch has shape (4, 8). What do 4 and 8 mean?",
         ["4 characters, 8 batches", "4 sequences (batch size) of 8 tokens (block size)", "4 layers, 8 heads"], 1)
    openq(nb, N, "Ask an LLM 'How many r in strawberry?'. Why might it struggle, given what you saw in section 4?",
              "The model never sees letters: it sees a few sub-word tokens such as 'str' + 'aw' + 'berry'. "
              "Counting letters means reasoning about pieces it was never directly shown.")
    nb.save(notebook_path("T1"))


# =====================================================================
# T2 · Bigram model   (Milestone 02)
# =====================================================================
def build_T2():
    N = "T2"
    nb = NB()
    header(nb, "T2", "The bigram model: the first machine that talks",
           "Predict the next character from the current one, first by counting, then by learning", 25,
           ["Build a language model by counting character pairs",
            "Generate text by sampling the next character again and again",
            "Read a loss value: what 4.17 and 2.5 mean",
            "Train the same model with gradient descent (the Part I engine)"],
           "`T2_deck.pptx` (same folder)")
    setup(nb)

    nb.md("""
    ## 1 · The simplest language model
    A **bigram** model looks at **one character** and predicts the next one.
    Learning it by counting: how often is each character followed by each other character?
    """)
    nb.code('''
    counts = torch.zeros((vocab_size, vocab_size))
    for a, b in zip(data[:-1].tolist(), data[1:].tolist()):
        counts[a, b] += 1

    # Show the counts for the letters a..z
    letters = [stoi[c] for c in "abcdefghijklmnopqrstuvwxyz"]
    plt.figure(figsize=(8, 8))
    plt.imshow(counts[letters][:, letters], cmap="Blues")
    plt.xticks(range(26), list("abcdefghijklmnopqrstuvwxyz")); plt.yticks(range(26), list("abcdefghijklmnopqrstuvwxyz"))
    plt.xlabel("next character"); plt.ylabel("current character"); plt.title("How often each pair appears"); plt.show()
    ''')
    nb.code('''
    probs = (counts + 1) / (counts + 1).sum(dim=1, keepdim=True)   # each row → probabilities (+1 smoothing)

    def top_next(ch, k=5):
        p = probs[stoi[ch]]
        best = torch.topk(p, k)
        return ", ".join(f"{decode([i.item()])!r} {v:.0%}" for v, i in zip(best.values, best.indices))

    for ch in ["q", "t", " ", "."]:
        print(f"after {ch!r}: {top_next(ch)}")
    ''')

    nb.md("""
    ## 2 · Let it talk: generation
    Start from a new line, pick the next character **at random according to the probabilities**, append it, repeat.
    """)
    nb.code('''
    g = torch.Generator().manual_seed(42)
    idx = stoi["\\n"]
    out = []
    for _ in range(300):
        idx = torch.multinomial(probs[idx], 1, generator=g).item()
        out.append(idx)
    print(decode(out))
    ''')
    nb.md("It *looks* a bit like a play (names, colons, line breaks) but makes no sense: it only ever sees **one** character back.")

    nb.md("""
    ## 3 · How good is it? The loss
    For every real next character in the validation text, ask the model "what probability did you give it?"
    Loss = average of `−log(probability)`. **Lower is better.**

    - A model that guesses uniformly among 65 characters: `−log(1/65) = 4.17`
    - A perfect model: `0`
    """)
    nb.code('''
    import math
    print("uniform guessing:", round(-math.log(1 / vocab_size), 3))

    a, b = val_data[:-1], val_data[1:]
    loss_counting = -torch.log(probs[a, b]).mean()
    print("counting bigram :", round(loss_counting.item(), 3))
    ''')

    nb.md("""
    ## 4 · Same model, learned with gradient descent
    Now we let a neural network learn the table, with **exactly the loop from Part I**:
    predict → measure (cross-entropy loss) → backpropagate → update.

    The model is a single embedding table of size 65 × 65: row = current character, columns = scores (**logits**) for the next one.
    """)
    nb.code('''
    class BigramLanguageModel(nn.Module):
        def __init__(self, vocab_size):
            super().__init__()
            self.table = nn.Embedding(vocab_size, vocab_size)

        def forward(self, idx, targets=None):
            logits = self.table(idx)                       # (B, T, vocab_size)
            loss = None
            if targets is not None:
                B, T, V = logits.shape
                loss = F.cross_entropy(logits.view(B * T, V), targets.view(B * T))
            return logits, loss

        @torch.no_grad()
        def generate(self, idx, max_new_tokens):
            for _ in range(max_new_tokens):
                logits, _ = self(idx)
                probs = F.softmax(logits[:, -1, :], dim=-1)     # scores → probabilities
                nxt = torch.multinomial(probs, 1)               # sample
                idx = torch.cat([idx, nxt], dim=1)              # append, repeat
            return idx

    model = BigramLanguageModel(vocab_size).to(device)
    xb, yb = get_batch("train", 32, 8)
    _, loss = model(xb, yb)
    print("loss before training:", round(loss.item(), 3), " (random weights ≈ a bit worse than 4.17)")
    ''')
    nb.code('''
    max_iters = 3000
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-2)
    history = []
    for step in range(max_iters):
        xb, yb = get_batch("train", 32, 8)
        logits, loss = model(xb, yb)          # 1. predict + 2. measure
        optimizer.zero_grad()
        loss.backward()                       # 3. backpropagation
        optimizer.step()                      #    update the weights
        history.append(loss.item())           # 4. repeat
        if step % 500 == 0:
            print(f"step {step:5d}  loss {loss.item():.3f}")

    plt.plot(history, alpha=.4); plt.title("Bigram training loss"); plt.xlabel("step"); plt.show()
    ''')
    nb.code('''
    @torch.no_grad()
    def val_loss(model, block_size=8, iters=50):
        model.eval()
        losses = [model(*get_batch("val", 64, block_size))[1].item() for _ in range(iters)]
        model.train()
        return sum(losses) / len(losses)

    print("validation loss, learned bigram:", round(val_loss(model), 3),
          " vs counting bigram:", round(loss_counting.item(), 3))
    start = torch.zeros((1, 1), dtype=torch.long, device=device)   # token 0 = new line
    print(decode(model.generate(start, 300)[0].tolist()))
    ''')
    nb.md("Both models land around **2.5**: gradient descent rediscovered the counting table by itself. Let's check:")
    nb.code('''
    learned = F.softmax(model.table.weight[stoi["q"]], dim=-1).detach().cpu()
    print("after 'q', counting says 'u':", round(probs[stoi["q"], stoi["u"]].item(), 2),
          "· learned says 'u':", round(learned[stoi["u"]].item(), 2))
    ''')

    nb.md("""
    ## 5 · The limit
    Whatever we do, this model only sees **one** previous character. To predict well after
    `"To be or not to b"` you need the whole sentence. Tokens must **talk to each other**: that is the next notebook.
    """)

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "What does a bigram model use to predict the next character?",
         ["The whole sentence", "Only the current (last) character", "The previous two words"], 1)
    quiz(nb, N, "Why is the loss of a random 65-character model about 4.17?",
         ["It's a constant of PyTorch", "−log(1/65) ≈ 4.17: each character gets probability 1/65",
          "Because 65 / 4.17 ≈ 15"], 1)
    quiz(nb, N, "The loss went from ~4.7 to ~2.5. What does that mean?",
         ["The model now gives higher probability to the characters that really come next",
          "The model now memorises the whole book", "The model is 2.5 times faster"], 0)
    quiz(nb, N, "What are 'logits'?",
         ["The final answer", "Raw scores for every possible next token; softmax turns them into probabilities",
          "The training data"], 1)
    quiz(nb, N, "How does the model generate text?",
         ["It copies sentences from the book", "Predict probabilities, sample one token, append it, repeat",
          "It picks words from a dictionary"], 1)
    openq(nb, N, "ChatGPT also 'just predicts the next token'. What is the big difference with our bigram?",
              "Context and scale. ChatGPT looks at thousands of previous tokens through attention, has billions of parameters "
              "instead of 4,225, and was trained on far more text. Same task and same loss, a vastly richer model.")
    nb.save(notebook_path("T2"))


# =====================================================================
# T3 · Context → attention   (Milestones 03 + 04)
# =====================================================================
def build_T3():
    N = "T3"
    nb = NB()
    header(nb, "T3", "From context to attention",
           "Let every token look back at the previous ones, and decide which matter", 30,
           ["Average past tokens with one matrix multiplication (the 'trick')",
            "Explain the causal mask: no peeking at the future",
            "Compute self-attention (Query, Key, Value) step by step",
            "Train a one-head attention model and look inside it"],
           "`T3_deck.pptx` (same folder)")
    setup(nb)

    nb.md("""
    ## 1 · First idea: average everything before me
    Each position takes the **average** of its own vector and all previous ones.
    Here are 4 tokens, each a 3-number vector:
    """)
    nb.code('''
    x = torch.tensor([[1., 2., 3.],
                      [2., 4., 6.],
                      [3., 6., 9.],
                      [4., 8., 12.]])
    T = x.shape[0]

    out = torch.zeros_like(x)
    for t in range(T):                  # slow version: a loop
        out[t] = x[:t + 1].mean(dim=0)
    print(out)
    ''')
    nb.md("""
    ## 2 · The matrix trick
    The same thing with **one matrix multiplication**: a lower-triangular matrix whose rows sum to 1.
    """)
    nb.code('''
    A = torch.tril(torch.ones(T, T))
    A = A / A.sum(dim=1, keepdim=True)
    print(A)
    print(A @ x)
    print("same as the loop:", torch.allclose(A @ x, out))
    ''')
    nb.md("""
    The zeros above the diagonal are the **causal mask**: token 2 cannot see tokens 3 and 4 (the future).
    When we generate text, the future doesn't exist yet, so the model must never learn to rely on it.

    ## 3 · Same matrix, built the "attention way"
    Start from **scores**, hide the future with `−∞`, then **softmax** turns each row into weights that sum to 1.
    """)
    nb.code('''
    scores = torch.zeros(T, T)                                         # all scores equal (for now)
    scores = scores.masked_fill(torch.tril(torch.ones(T, T)) == 0, float("-inf"))
    print(scores)
    weights = F.softmax(scores, dim=-1)                                # exp(−∞) = 0
    print(weights)
    ''')
    nb.md("""
    Equal scores → plain average. But *language isn't an average*: in
    *"The animal didn't cross the street because **it** was too tired"*, the word **it** should listen mostly to **animal**.

    👉 What if the scores were **computed from the tokens themselves**? That is **self-attention**.

    ## 4 · Self-attention: Query, Key, Value
    Every token produces three vectors with three learned matrices:
    - **Query**: *what am I looking for?*
    - **Key**: *what do I contain?*
    - **Value**: *what do I pass on if you pick me?*

    `score(i → j) = query_i · key_j`, then scale by `√d`, mask the future, softmax, and mix the values:

    $$\\text{Attention}(Q,K,V) = \\text{softmax}\\left(\\frac{QK^T}{\\sqrt{d}} + M\\right)V$$
    """)
    nb.code('''
    torch.manual_seed(0)
    B, T, C = 1, 8, 16            # 1 sequence, 8 tokens, 16 numbers per token
    head_size = 16
    x = torch.randn(B, T, C)

    query = nn.Linear(C, head_size, bias=False)
    key   = nn.Linear(C, head_size, bias=False)
    value = nn.Linear(C, head_size, bias=False)

    q, k, v = query(x), key(x), value(x)                          # (B, T, 16) each
    scores = q @ k.transpose(-2, -1) / head_size ** 0.5           # (B, T, T): every token vs every token
    scores = scores.masked_fill(torch.tril(torch.ones(T, T)) == 0, float("-inf"))
    weights = F.softmax(scores, dim=-1)                           # each row sums to 1
    out = weights @ v                                             # (B, T, 16)

    print("x", tuple(x.shape), "→ scores", tuple(scores.shape), "→ out", tuple(out.shape))
    print("rows sum to 1:", torch.allclose(weights.sum(-1), torch.ones(B, T)))
    plt.imshow(weights[0].detach(), cmap="viridis")
    plt.xlabel("looks at token (key)"); plt.ylabel("token (query)"); plt.colorbar()
    plt.title("Attention weights: no longer equal, and never the future"); plt.show()
    ''')
    nb.md("""
    ### Why divide by √d?
    A dot product of two random `d`-dimensional vectors has variance ≈ `d`. Big scores make softmax pick
    one token almost always, and learning stalls. Dividing by `√d` brings the variance back to ≈ 1.
    """)
    nb.code('''
    d = 64
    qs, ks = torch.randn(10000, d), torch.randn(10000, d)
    dots = (qs * ks).sum(-1)
    print(f"variance of q·k      : {dots.var():.1f}  (≈ d = {d})")
    print(f"variance of q·k / √d : {(dots / d ** 0.5).var():.2f}  (≈ 1)")
    s = torch.tensor([2.0, 1.0, 0.1])
    print("softmax(s)     :", [round(v, 2) for v in F.softmax(s, -1).tolist()], " ← slide example")
    print("softmax(s × 8) :", [round(v, 2) for v in F.softmax(s * 8, -1).tolist()], " ← too peaky")
    ''')

    nb.md("""
    ## 5 · A language model with one attention head
    Bigram + two new ingredients:
    1. **Position embeddings**: attention alone doesn't know word order, so we add a learned vector per position.
    2. **One attention head**: each token gathers information from the previous ones.
    """)
    nb.code('''
    block_size, n_embd = 32, 32

    class Head(nn.Module):
        def __init__(self, n_embd, head_size, block_size):
            super().__init__()
            self.key = nn.Linear(n_embd, head_size, bias=False)
            self.query = nn.Linear(n_embd, head_size, bias=False)
            self.value = nn.Linear(n_embd, head_size, bias=False)
            self.register_buffer("tril", torch.tril(torch.ones(block_size, block_size)))

        def forward(self, x):
            B, T, C = x.shape
            q, k, v = self.query(x), self.key(x), self.value(x)
            w = q @ k.transpose(-2, -1) * k.shape[-1] ** -0.5
            w = w.masked_fill(self.tril[:T, :T] == 0, float("-inf"))
            w = F.softmax(w, dim=-1)
            self.last_weights = w.detach()          # kept so we can look at it later
            return w @ v

    class OneHeadLM(nn.Module):
        def __init__(self):
            super().__init__()
            self.tok_emb = nn.Embedding(vocab_size, n_embd)
            self.pos_emb = nn.Embedding(block_size, n_embd)
            self.head = Head(n_embd, n_embd, block_size)
            self.lm_head = nn.Linear(n_embd, vocab_size)

        def forward(self, idx, targets=None):
            B, T = idx.shape
            x = self.tok_emb(idx) + self.pos_emb(torch.arange(T, device=idx.device))
            x = self.head(x)
            logits = self.lm_head(x)
            loss = None if targets is None else F.cross_entropy(logits.view(B * T, -1), targets.view(B * T))
            return logits, loss

        @torch.no_grad()
        def generate(self, idx, max_new_tokens):
            for _ in range(max_new_tokens):
                logits, _ = self(idx[:, -block_size:])        # never more than block_size of context
                nxt = torch.multinomial(F.softmax(logits[:, -1], dim=-1), 1)
                idx = torch.cat([idx, nxt], dim=1)
            return idx

    class BigramLM(nn.Module):                     # from T2, for comparison
        def __init__(self):
            super().__init__()
            self.table = nn.Embedding(vocab_size, vocab_size)
        def forward(self, idx, targets=None):
            logits = self.table(idx)
            B, T, V = logits.shape
            loss = None if targets is None else F.cross_entropy(logits.view(B * T, V), targets.view(B * T))
            return logits, loss

    @torch.no_grad()
    def val_loss(model, iters=50):
        model.eval()
        l = sum(model(*get_batch("val", 64, block_size))[1].item() for _ in range(iters)) / iters
        model.train()
        return l

    def train(model, max_iters, lr):
        opt = torch.optim.AdamW(model.parameters(), lr=lr)
        for step in range(max_iters):
            _, loss = model(*get_batch("train", 32, block_size))
            opt.zero_grad(); loss.backward(); opt.step()
        return model
    print("Models defined ✅")
    ''')
    nb.code('''
    max_iters = 3000
    torch.manual_seed(1337)
    bigram = train(BigramLM().to(device), max_iters, lr=1e-2)
    attn = train(OneHeadLM().to(device), max_iters, lr=3e-3)

    print(f"validation loss · bigram         : {val_loss(bigram):.3f}")
    print(f"validation loss · 1 attention head: {val_loss(attn):.3f}   (lower is better)")
    print("parameters:", sum(p.numel() for p in bigram.parameters()), "vs",
          sum(p.numel() for p in attn.parameters()))
    ''')
    nb.code('''
    start = torch.zeros((1, 1), dtype=torch.long, device=device)
    print(decode(attn.generate(start, 300)[0].tolist()))
    ''')

    nb.md("""
    ## 6 · Look inside: what does each character attend to?
    Each row is one character; bright squares show which earlier characters it listened to.
    """)
    nb.code('''
    snippet = "ROMEO:\\nBut soft, what light throu"[:block_size]
    idx = torch.tensor([encode(snippet)], device=device)
    attn.eval(); attn(idx); attn.train()
    W = attn.head.last_weights[0].cpu()
    labels = [repr(c)[1:-1] for c in snippet]
    plt.figure(figsize=(9, 9))
    plt.imshow(W, cmap="viridis")
    plt.xticks(range(len(labels)), labels); plt.yticks(range(len(labels)), labels)
    plt.title("Learned attention (one head)"); plt.colorbar(); plt.show()
    ''')
    nb.md("⚠️ Attention weights show *how information is mixed*, not necessarily *what the model 'thinks' is important*. Read them with care.")

    nb.md("""
    ## 7 · Proof that it never peeks at the future
    Change the **end** of the input. The predictions for the **beginning** must not move.
    """)
    nb.code('''
    a = torch.tensor([encode("To be or not to be")], device=device)
    b = torch.tensor([encode("To be or XYZQW!?ab")], device=device)
    attn.eval()
    la, _ = attn(a); lb, _ = attn(b)
    print("first 9 positions identical:", torch.allclose(la[:, :9], lb[:, :9]))
    print("later positions identical  :", torch.allclose(la[:, 9:], lb[:, 9:]))
    ''')

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "In the causal mask, why are positions above the diagonal set to −∞ before softmax?",
         ["To make training faster", "exp(−∞) = 0, so a token gives zero weight to future tokens",
          "To make the matrix symmetric"], 1)
    quiz(nb, N, "In attention, what does the Query of a token represent?",
         ["What the token contains", "What the token is looking for", "The token's position"], 1,
         "Key = what I contain, Value = what I pass on.")
    quiz(nb, N, "Plain averaging gives every past token the same weight. What does attention change?",
         ["Nothing, it is just faster", "The weights are computed from the tokens themselves, so each token chooses whom to listen to",
          "It looks at future tokens too"], 1)
    quiz(nb, N, "Why do we add position embeddings?",
         ["Attention by itself ignores word order: 'dog bites man' would look like 'man bites dog'",
          "To make the model bigger", "To replace the token embeddings"], 0)
    quiz(nb, N, "Why divide the scores by √d?",
         ["To keep scores around variance 1 so softmax doesn't become too peaky", "To save memory", "It is optional decoration"], 0)
    openq(nb, N, "Our one-head model is better than the bigram, but its text is still nonsense. What do you think is missing?",
              "Several heads looking for different relationships, computation after the communication (a feed-forward network), "
              "depth (many stacked blocks), plus residual connections and normalisation so that deep stacks train well. "
              "That is the Transformer, in the next notebook.")
    nb.save(notebook_path("T3"))


# =====================================================================
# T4 · Mini-GPT   (Milestones 05 + 06 + 07)
# =====================================================================
def build_T4():
    N = "T4"
    nb = NB()
    header(nb, "T4", "Mini-GPT: a Transformer that writes Shakespeare",
           "Multi-head attention + feed-forward + residuals + LayerNorm, stacked, trained, and sampled", 30,
           ["Name the parts of a Transformer block and what each one does",
            "Train a small GPT on a GPU in a few minutes",
            "Control generation with temperature",
            "Explain what separates our mini-GPT from ChatGPT"],
           "`T4_deck.pptx` (same folder)")
    nb.md("""
    > ⚡ **Before you start:** *Runtime → Change runtime type → T4 GPU*. It also runs on CPU, but with a smaller model.
    """)
    setup(nb)

    nb.md("""
    ## 1 · The architecture
    ```
    token IDs ─► token embedding + position embedding
              ─► [ Transformer block ] × n_layer
                    x = x + MultiHeadAttention(LayerNorm(x))   ← tokens talk to each other
                    x = x + FeedForward(LayerNorm(x))          ← each token thinks on its own
              ─► LayerNorm ─► Linear ─► scores for the next token
    ```
    | Part | Role |
    |---|---|
    | **Multi-head attention** | several heads in parallel, each can learn a different relation |
    | **Feed-forward** | Linear (×4 wider) → GELU → Linear: computation inside each token |
    | **Residual `x + …`** | each block *adds a correction* instead of rewriting everything, a highway for gradients |
    | **LayerNorm** | keeps the numbers in a stable range |
    | **Dropout** | randomly switches off neurons during training to reduce overfitting |
    """)
    nb.code('''
    class MultiHeadAttention(nn.Module):
        def __init__(self, n_embd, n_head, block_size, dropout):
            super().__init__()
            self.n_head = n_head
            self.qkv = nn.Linear(n_embd, 3 * n_embd, bias=False)    # Q, K, V for all heads at once
            self.proj = nn.Linear(n_embd, n_embd)                   # mixes the heads' outputs
            self.drop = nn.Dropout(dropout)
            self.register_buffer("tril", torch.tril(torch.ones(block_size, block_size)))

        def forward(self, x):
            B, T, C = x.shape
            q, k, v = self.qkv(x).split(C, dim=2)
            # (B, T, C) → (B, n_head, T, head_size): every head works separately
            q, k, v = [t.view(B, T, self.n_head, C // self.n_head).transpose(1, 2) for t in (q, k, v)]
            att = q @ k.transpose(-2, -1) * k.shape[-1] ** -0.5          # (B, n_head, T, T)
            att = att.masked_fill(self.tril[:T, :T] == 0, float("-inf"))
            att = F.softmax(att, dim=-1)
            self.last_att = att.detach()
            y = self.drop(att) @ v                                      # (B, n_head, T, head_size)
            y = y.transpose(1, 2).contiguous().view(B, T, C)            # glue the heads back together
            return self.drop(self.proj(y))

    class FeedForward(nn.Module):
        def __init__(self, n_embd, dropout):
            super().__init__()
            self.net = nn.Sequential(nn.Linear(n_embd, 4 * n_embd), nn.GELU(),
                                     nn.Linear(4 * n_embd, n_embd), nn.Dropout(dropout))
        def forward(self, x):
            return self.net(x)

    class Block(nn.Module):
        def __init__(self, n_embd, n_head, block_size, dropout):
            super().__init__()
            self.ln1, self.ln2 = nn.LayerNorm(n_embd), nn.LayerNorm(n_embd)
            self.attn = MultiHeadAttention(n_embd, n_head, block_size, dropout)
            self.ffwd = FeedForward(n_embd, dropout)
        def forward(self, x):
            x = x + self.attn(self.ln1(x))     # communicate
            x = x + self.ffwd(self.ln2(x))     # compute
            return x

    class GPT(nn.Module):
        def __init__(self, vocab_size, n_embd, n_head, n_layer, block_size, dropout):
            super().__init__()
            self.block_size = block_size
            self.tok_emb = nn.Embedding(vocab_size, n_embd)
            self.pos_emb = nn.Embedding(block_size, n_embd)
            self.blocks = nn.Sequential(*[Block(n_embd, n_head, block_size, dropout) for _ in range(n_layer)])
            self.ln_f = nn.LayerNorm(n_embd)
            self.lm_head = nn.Linear(n_embd, vocab_size)

        def forward(self, idx, targets=None):
            B, T = idx.shape
            x = self.tok_emb(idx) + self.pos_emb(torch.arange(T, device=idx.device))
            x = self.blocks(x)
            logits = self.lm_head(self.ln_f(x))
            loss = None if targets is None else F.cross_entropy(logits.view(B * T, -1), targets.view(B * T))
            return logits, loss

        @torch.no_grad()
        def generate(self, idx, max_new_tokens, temperature=1.0, top_k=None):
            for _ in range(max_new_tokens):
                logits, _ = self(idx[:, -self.block_size:])
                logits = logits[:, -1, :] / temperature               # temperature reshapes the distribution
                if top_k is not None:
                    v, _ = torch.topk(logits, top_k)
                    logits[logits < v[:, [-1]]] = float("-inf")      # keep only the k best candidates
                nxt = torch.multinomial(F.softmax(logits, dim=-1), 1)
                idx = torch.cat([idx, nxt], dim=1)
            return idx
    print("GPT defined ✅")
    ''')

    nb.md("""
    ## 2 · Choose a size and count the parameters
    The settings adapt to your hardware. Each block has about `12 × n_embd²` parameters.
    """)
    nb.code('''
    if device == "cuda":
        n_embd, n_head, n_layer, block_size, batch_size = 192, 6, 6, 128, 64
        max_iters = 3000
    else:   # smaller model so it finishes on a laptop CPU
        n_embd, n_head, n_layer, block_size, batch_size = 96, 4, 3, 64, 32
        max_iters = 1500
    dropout, lr, eval_interval = 0.1, 1e-3, 250
    eval_iters = 50

    torch.manual_seed(1337)
    model = GPT(vocab_size, n_embd, n_head, n_layer, block_size, dropout).to(device)
    n_params = sum(p.numel() for p in model.parameters())
    print(f"{n_params:,} parameters  ({n_layer} blocks × ~12·{n_embd}² = {n_layer * 12 * n_embd ** 2:,} in the blocks)")
    print("GPT-3 has 175,000,000,000 →", f"{175e9 / n_params:,.0f}× bigger")
    ''')

    nb.md("""
    ## 3 · Train it
    The exact same loop as the neuron in Part I and the bigram in T2. Only the model changed.
    ⏱️ About 2–4 minutes on a T4 GPU. Watch the **validation** loss: it measures text the model never trained on.
    """)
    nb.code('''
    import time

    @torch.no_grad()
    def estimate_loss():
        model.eval()
        out = {}
        for split in ["train", "val"]:
            out[split] = sum(model(*get_batch(split, batch_size, block_size))[1].item()
                             for _ in range(eval_iters)) / eval_iters
        model.train()
        return out

    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    curve, t0 = [], time.time()
    for step in range(max_iters + 1):
        if step % eval_interval == 0:
            l = estimate_loss(); curve.append((step, l["train"], l["val"]))
            print(f"step {step:5d} | train {l['train']:.3f} | val {l['val']:.3f} | {time.time() - t0:5.0f}s")
        xb, yb = get_batch("train", batch_size, block_size)
        _, loss = model(xb, yb)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()

    s, tr, va = zip(*curve)
    plt.plot(s, tr, label="train"); plt.plot(s, va, label="validation")
    plt.axhline(2.5, ls="--", c="gray", label="bigram (T2)"); plt.legend(); plt.xlabel("step"); plt.ylabel("loss")
    plt.title("Mini-GPT learning"); plt.show()
    ''')

    nb.md("## 4 · Let it talk")
    nb.code('''
    model.eval()
    prompt = "ROMEO:\\n"
    idx = torch.tensor([encode(prompt)], device=device)
    print(decode(model.generate(idx, 500, temperature=0.8, top_k=20)[0].tolist()))
    ''')
    nb.md("""
    Compare with the bigram's output in T2: names, line structure, real words, rhythm.
    Same task (predict the next character), a better model.

    🔧 **Try it:** change `prompt` to `"JULIET:\\n"` or `"KING HENRY:\\n"` or your own words (only characters Shakespeare used!).

    ## 5 · Temperature: how adventurous should it be?
    `p = softmax(scores / T)`. Low T → safe and repetitive. High T → creative, then chaotic.
    """)
    nb.code('''
    scores = torch.tensor([2.0, 1.0, 0.1])
    for T in [0.5, 1.0, 2.0]:
        print(f"T = {T}: probabilities {[round(v, 2) for v in F.softmax(scores / T, -1).tolist()]}")
    ''')
    nb.code('''
    for T in [0.3, 1.0, 1.8]:
        torch.manual_seed(0)
        out = model.generate(torch.tensor([encode("JULIET:\\n")], device=device), 200, temperature=T)
        print(f"────────── temperature {T} ──────────")
        print(decode(out[0].tolist()))
    ''')

    nb.md("""
    ## 6 · Inside the heads
    The attention of each head in the **last** block, for one line of text.
    Different heads tend to learn different patterns; nobody assigned them a job.
    """)
    nb.code('''
    line = "First Citizen:\\nWe are accounted poor"
    idx = torch.tensor([encode(line)], device=device)
    model(idx)
    att = model.blocks[-1].attn.last_att[0].cpu()        # (n_head, T, T)
    fig, axes = plt.subplots(1, n_head, figsize=(3 * n_head, 3))
    for h in range(n_head):
        axes[h].imshow(att[h], cmap="viridis"); axes[h].set_title(f"head {h}"); axes[h].axis("off")
    plt.show()
    ''')

    nb.md("""
    ## 7 · From our mini-GPT to ChatGPT
    | | Our mini-GPT | GPT-3 / ChatGPT-class models |
    |---|---|---|
    | Tokens | 65 characters | ~100,000 sub-words |
    | Training text | 1 MB of Shakespeare | hundreds of billions of tokens |
    | Parameters | ~ a few million | 175 billion and more |
    | Context | 64–128 characters | thousands to millions of tokens |
    | Training | minutes on 1 GPU | weeks on thousands of GPUs |

    What we did is **step 1, pre-training**: a document completer that babbles Shakespeare.
    To become an *assistant*, ChatGPT adds:
    2. **Supervised fine-tuning**: train on example conversations written by people → it learns to answer.
    3. **Preference tuning (RLHF)**: people rank answers → it learns to be more helpful and safe.

    The engine never changes: **predict the next token, measure the loss, backpropagate, update.**
    """)

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "In a Transformer block, what is the job of attention vs the feed-forward network?",
         ["Attention: tokens exchange information. Feed-forward: each token processes what it gathered",
          "Attention stores facts, feed-forward reads the input", "They do the same thing twice"], 0)
    quiz(nb, N, "What does a residual connection x = x + f(x) do?",
         ["It deletes the input", "Each block adds a correction to the existing representation, which keeps gradients flowing in deep stacks",
          "It doubles the number of parameters"], 1)
    quiz(nb, N, "Why use several attention heads instead of one?",
         ["Each head can learn a different kind of relationship in parallel", "Heads make the model look at the future",
          "One head cannot be trained"], 0)
    quiz(nb, N, "You want a model to write precise code. Which temperature?",
         ["Low (e.g. 0.2): predictable and focused", "High (e.g. 1.8): creative", "Temperature doesn't matter"], 0)
    quiz(nb, N, "Our mini-GPT invents plausible-looking but fake Shakespeare lines. Which LLM limit does this illustrate?",
         ["Context window", "Hallucination: trained to be plausible, not guaranteed to be true", "Knowledge cutoff"], 1)
    quiz(nb, N, "What turns a pre-trained GPT into a helpful assistant like ChatGPT?",
         ["More Shakespeare", "Fine-tuning on human-written conversations, then learning from human preferences (RLHF)",
          "A bigger temperature"], 1)
    openq(nb, N, "Debate: our model has never 'understood' Shakespeare, yet it writes like him. Does ChatGPT understand, or only predict?",
              "There is no single right answer: this is the opening question of the debate. Arguments for 'only predicts': the objective is "
              "next-token prediction, and it hallucinates. Arguments for 'some understanding': to predict well at scale, models build internal "
              "representations of grammar, facts and reasoning patterns. Ask: what would count as evidence either way?")
    nb.md("""
    ---
    ### 🎉 You built a GPT from scratch
    **Text → tokens → embeddings → attention → Transformer blocks → next-token probabilities → sampling.**
    Every step is a function you can now explain, trained by the same loop you saw on a single neuron.

    *Based on Andrej Karpathy's "Let's build GPT: from scratch, in code, spelled out".*
    """)
    nb.save(notebook_path("T4"))


def build_wrapup():
    debate = [
        ("Our mini-GPT writes like Shakespeare without understanding him. Does ChatGPT understand, or only predict?",
         "For 'only predicts': the training objective is next-token prediction, and models hallucinate fluently. "
         "For 'some understanding': predicting well at scale forces models to build internal representations of grammar, "
         "facts and reasoning patterns. Push the room on what would count as evidence either way."),
        ("Who is responsible when an AI is biased or wrong: the data, the developers, the company, or the user?",
         "A model reproduces patterns in its training data (Part I, 'biased data'). Responsibility is shared: data collection, "
         "design and testing choices, deployment decisions, and how users verify outputs."),
        ("Which skills and jobs change first, and how do we prepare?",
         "Tasks that are text-heavy and easy to verify change first (drafting, summarising, boilerplate code). Durable skills: "
         "problem framing, checking and evaluating outputs, domain expertise, and understanding how the tools work, as today."),
        ("How can we use AI for studying without losing the learning?",
         "Use it as a tutor, not a ghost-writer: ask for explanations and quizzes, attempt problems first, then compare. "
         "Learning happens in the 'predict, measure the error, adjust' loop, in your head too."),
        ("Our model only saw 128 characters at a time and 1 MB of text. What would you change first to make it better, and why?",
         "More and more varied data, sub-word tokens, a longer context, a bigger model (more blocks, more heads), and longer training "
         "on better hardware: the 'scale' slide. Then fine-tuning to make it answer instead of continue."),
    ]
    for q, a in debate:
        KEY.add_open("99", q, a, label="Debate")


if __name__ == "__main__":
    build_T1(); build_T2(); build_T3(); build_T4(); build_wrapup()
    KEY.save()
