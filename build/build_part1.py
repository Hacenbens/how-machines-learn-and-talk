"""Builds the Part I notebooks: How the machine LEARNS (L1, L2, L3)."""
from nb_utils import NB, header, QUIZ_HELPER
from answer_key import KEY
from milestones import notebook_path

OUT = "../notebooks"


def setup(nb, extra=""):
    nb.code("import numpy as np\nimport matplotlib.pyplot as plt\n" + extra + "\n\n" + QUIZ_HELPER
            + "\n\nprint('Ready ✅')")


def openq(nb, nbname, q, answer):
    nb.open_q(q, answer)
    KEY.add_open(nbname, q, answer)


def quiz(nb, nbname, q, opts, a, explain=""):
    nb.quiz(q, opts, a, explain)
    KEY.add(nbname, q, opts, a, explain)


# =====================================================================
# L1 · From rules to learning
# =====================================================================
def build_L1():
    N = "L1"
    nb = NB()
    header(nb, "L1", "From rules to learning",
           "Writing rules by hand vs letting the machine find them", 20,
           ["Explain why hand-written rules break down",
            "Train a tiny spam filter that *learns* its rules from examples",
            "Say where the 'knowledge' of a model lives (hint: in numbers)"],
           "`L1_deck.pptx` (same folder)")
    setup(nb, "from collections import Counter")

    nb.md("""
    ## 1 · The old way: a human writes the rules
    This is the spam filter from the slides. A programmer typed every rule.
    """)
    nb.code("""
    def is_spam_rules(text):
        text = text.lower()
        if "free money" in text:
            return True
        if "you won a prize" in text:
            return True
        return False

    print(is_spam_rules("Get FREE MONEY now!!!"))       # caught
    print(is_spam_rules("Meeting moved to 3pm"))        # fine
    print(is_spam_rules("Claim your fr3e m0ney today")) # the spammer changed one letter...
    """)
    nb.md("""
    The last one slipped through. Spammers change their words faster than we can write rules.
    That is the **knowledge bottleneck** of rule-based AI.

    ## 2 · Our data: examples with answers (labels)
    Instead of rules, we collect examples and say which ones are spam (`1`) or not (`0`).
    This is **supervised learning**: flashcards with the answer on the back.
    """)
    nb.code("""
    emails = [
        ("win a free prize now", 1), ("claim your free money today", 1),
        ("you won a cash prize click here", 1), ("cheap pills discount offer", 1),
        ("urgent claim your reward now", 1), ("free gift card winner click", 1),
        ("exclusive offer win money fast", 1), ("click here to claim free cash", 1),
        ("congratulations you are a winner", 1), ("limited offer cheap prize now", 1),
        ("meeting moved to friday afternoon", 0), ("can you send me the course notes", 0),
        ("lunch at the cafeteria tomorrow", 0), ("the exam starts at nine", 0),
        ("here are the slides from today", 0), ("are you coming to the club meeting", 0),
        ("please review my project report", 0), ("happy birthday see you tonight", 0),
        ("the workshop is in room twelve", 0), ("thanks for your help with the code", 0),
    ]
    print(len(emails), "labelled examples")
    """)

    nb.md("""
    ## 3 · The machine finds the rules: counting words
    The simplest learner: count how often each word appears in spam vs normal emails.
    A word seen mostly in spam gets a **positive weight**; a word seen mostly in normal mail gets a **negative weight**.

    These weights *are* the learned rules. Nobody typed them.
    """)
    nb.code("""
    spam_words, ham_words = Counter(), Counter()
    for text, label in emails:
        (spam_words if label == 1 else ham_words).update(text.split())

    vocab = set(spam_words) | set(ham_words)
    # log-ratio with +1 smoothing: >0 means "spammy", <0 means "normal"
    weights = {w: np.log((spam_words[w] + 1) / (ham_words[w] + 1)) for w in vocab}

    for w, v in sorted(weights.items(), key=lambda kv: -kv[1])[:8]:
        print(f"{w:12s} {v:+.2f}")
    print("...")
    for w, v in sorted(weights.items(), key=lambda kv: kv[1])[:5]:
        print(f"{w:12s} {v:+.2f}")
    """)
    nb.code("""
    def is_spam_learned(text):
        score = sum(weights.get(w, 0.0) for w in text.lower().split())
        return bool(score > 0), round(float(score), 2)

    for t in ["claim your free prize", "see you at the meeting",
              "win cash now", "send me the report please"]:
        print(f"{t!r:30} -> spam={is_spam_learned(t)}")
    """)
    nb.md("""
    🔧 **Try it:** add 3 new spam emails using words like `"crypto"` or `"bonus"` to the list in section 2,
    re-run sections 2 → 3, and test `is_spam_learned("crypto bonus now")`.
    The model updates its rules **by itself**, from data.
    """)
    nb.code("""
    # 🔧 Your turn: test any sentence
    print(is_spam_learned("free crypto bonus for the winner"))
    """)

    nb.md("""
    ## 4 · Where does the knowledge live?
    In the rule-based filter: in the **code** a human typed.
    In the learned filter: in a **table of numbers** (the weights). Let's see how many.
    """)
    nb.code("""
    print("Number of learned parameters:", len(weights))
    print("A large language model has billions of them.")
    """)

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "In machine learning, what goes INTO the computer and what comes OUT?",
         ["Rules + data in, answers out", "Data + answers in, rules (the model) out",
          "Only answers in, data out"], 1,
         "We give examples with answers; the computer produces the rules, i.e. the model.")
    quiz(nb, N, "Our spam data has a label (spam / not spam) for every email. Which learning style is that?",
         ["Supervised", "Unsupervised", "Reinforcement"], 0,
         "Labelled examples = supervised learning (flashcards with the answer on the back).")
    quiz(nb, N, "Where does the 'knowledge' of the learned spam filter live?",
         ["In if/else statements", "In the weights: numbers learned from data", "In the internet"], 1,
         "The weights are the model.")
    quiz(nb, N, "Which of these is AI but NOT machine learning?",
         ["A neural network recognising cats", "ChatGPT", "Deep Blue's hand-tuned chess rules"], 2,
         "Rule-based systems are AI, but they do not learn from data.")
    openq(nb, N, "Our learned filter would be fooled by 'fr3e m0ney' too. What would fix it?",
              "More (and more varied) training data that contains these tricks. A model only knows what its data shows it. "
              "Real filters also look at characters, not only whole words, which is exactly why LLMs use *tokens* (Part II).")
    nb.save(notebook_path("L1"))


# =====================================================================
# L2 · The neuron and gradient descent
# =====================================================================
def build_L2():
    N = "L2"
    nb = NB()
    header(nb, "L2", "One neuron and gradient descent",
           "Guess, measure the error, adjust, repeat", 25,
           ["Fit a line to data by gradient descent",
            "See what the learning rate does (too small / just right / too big)",
            "Compute one neuron and one backpropagation step with real numbers",
            "See why one neuron cannot learn XOR"],
           "`L2_deck.pptx` (same folder)")
    setup(nb)

    nb.md("""
    ## 1 · Data: house size → price
    The simplest learner is a straight line: `price = w × size + b`. Two knobs: **w** and **b**.
    """)
    nb.code("""
    rng = np.random.default_rng(0)
    size = rng.uniform(40, 160, 30)                    # m²
    price = 1.5 * size + 20 + rng.normal(0, 12, 30)    # thousands, with noise

    plt.scatter(size, price); plt.xlabel("Size (m²)"); plt.ylabel("Price (k)")
    plt.title("Our training data"); plt.show()
    """)

    nb.md("""
    ## 2 · The learning loop: predict → measure → adjust → repeat
    - **Predict:** `pred = w*x + b`
    - **Measure:** the *loss* = mean squared error
    - **Adjust:** move each knob a little *downhill*: `w ← w − lr × slope`
    """)
    nb.code("""
    x = (size - size.mean()) / size.std()      # rescale so the steps behave nicely
    y = price

    w, b, lr = 0.0, 0.0, 0.1
    history = []
    for step in range(50):
        pred = w * x + b                      # 1. predict
        loss = np.mean((pred - y) ** 2)       # 2. measure
        dw = np.mean(2 * (pred - y) * x)      #    slope of the loss w.r.t. w
        db = np.mean(2 * (pred - y))          #    slope of the loss w.r.t. b
        w -= lr * dw                          # 3. adjust
        b -= lr * db
        history.append(loss)                  # 4. repeat
        if step % 10 == 0:
            print(f"step {step:2d}  loss {loss:9.1f}  w {w:6.2f}  b {b:6.2f}")

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(history); ax[0].set_title("Loss goes down"); ax[0].set_xlabel("step")
    ax[1].scatter(size, price); ax[1].plot(np.sort(size), w * np.sort(x) + b, "r")
    ax[1].set_title("The learned line"); plt.show()

    # w was learned on rescaled sizes; convert it back to "price per m²"
    print(f"Each extra m² adds about {w / size.std():.2f}k  (the true value used to make the data: 1.5k)")
    """)

    nb.md("""
    ## 3 · The learning rate: how big is each step?
    Same as slide 35: loss `L(w) = (w − 3)²`, start at `w = 0`, ten steps.
    """)
    nb.code("""
    def descend(lr, steps=10, w=0.0):
        path = [w]
        for _ in range(steps):
            grad = 2 * (w - 3)        # slope of (w-3)^2
            w = w - lr * grad
            path.append(w)
        return path

    for lr in [0.01, 0.1, 1.1]:
        p = descend(lr)
        print(f"lr = {lr:<5} → w after 10 steps = {p[-1]:8.3f}")
        plt.plot(p, marker="o", label=f"lr={lr}")
    plt.axhline(3, color="k", ls="--", label="target w=3")
    plt.ylim(-20, 10); plt.legend(); plt.xlabel("step"); plt.ylabel("w"); plt.show()
    """)
    nb.md("🔧 **Try it:** find the largest learning rate that still converges. (Hint: try 0.5, 0.9, 1.0.)")
    nb.code("""
    # 🔧 change me
    print(descend(0.5)[-1])
    """)

    nb.md("""
    ## 4 · The artificial neuron
    `a = f(w1·x1 + w2·x2 + w3·x3 + b)`: weighted sum, plus bias, through an activation.
    Slide 22: *should I go to the beach?*
    """)
    nb.code("""
    sigmoid = lambda z: 1 / (1 + np.exp(-z))

    x = np.array([1, 1, 0])          # sunny? friends free? exam tomorrow?
    w = np.array([0.7, 0.4, 0.9])
    b = -0.8
    z = x @ w + b
    print("z =", round(z, 3))
    print("step activation →", int(z > 0))
    print("sigmoid activation →", round(sigmoid(z), 3), "(57% in favour)")
    """)
    nb.code("""
    zs = np.linspace(-5, 5, 200)
    for name, f in {"step": lambda z: (z > 0) * 1.0, "sigmoid": sigmoid,
                    "tanh": np.tanh, "ReLU": lambda z: np.maximum(0, z)}.items():
        plt.plot(zs, f(zs), label=name)
    plt.legend(); plt.title("Activation functions"); plt.grid(alpha=.3); plt.show()
    """)

    nb.md("""
    ## 5 · Backpropagation with real numbers (slide 37)
    One neuron, one example: `x = 2, w = 0.5, b = 0`, target `y = 1`, learning rate `0.5`.
    The chain rule passes the blame backwards: `dL/dw = dL/da × da/dz × dz/dw`.
    """)
    nb.code("""
    x, w, b, y, lr = 2.0, 0.5, 0.0, 1.0, 0.5

    # forward
    z = w * x + b
    a = sigmoid(z)
    L = 0.5 * (a - y) ** 2
    print(f"forward : z={z:.3f}  a={a:.4f}  loss={L:.4f}")

    # backward (chain rule, one link at a time)
    dL_da = a - y
    da_dz = a * (1 - a)
    dz_dw = x
    dL_dw = dL_da * da_dz * dz_dw
    print(f"backward: dL/da={dL_da:.4f}  da/dz={da_dz:.4f}  dz/dw={dz_dw}  →  dL/dw={dL_dw:.4f}")

    # update
    w = w - lr * dL_dw
    a_new = sigmoid(w * x + b)
    print(f"update  : w={w:.4f}  new a={a_new:.4f}  new loss={0.5 * (a_new - y) ** 2:.4f}")
    """)
    nb.code("""
    # The whole training loop (slide 38): repeat it 50 times
    w, b = 0.5, 0.0
    losses = []
    for epoch in range(50):
        a = sigmoid(w * x + b)
        losses.append(0.5 * (a - y) ** 2)
        d = (a - y) * a * (1 - a)
        w -= lr * d * x
        b -= lr * d
    plt.plot(losses); plt.title("One neuron learning"); plt.xlabel("epoch"); plt.ylabel("loss"); plt.show()
    print("final output:", round(sigmoid(w * x + b), 3), "(target 1)")
    """)

    nb.md("""
    ## 6 · The limit: one neuron draws one straight line
    We train one sigmoid neuron on AND, OR and XOR. Watch what happens to XOR.
    """)
    nb.code("""
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    targets = {"AND": [0, 0, 0, 1], "OR": [0, 1, 1, 1], "XOR": [0, 1, 1, 0]}

    def train_neuron(X, Y, steps=5000, lr=1.0):
        w, b = np.zeros(2), 0.0
        for _ in range(steps):
            a = sigmoid(X @ w + b)
            d = (a - Y) * a * (1 - a)
            w -= lr * X.T @ d
            b -= lr * d.sum()
        return w, b

    for name, Y in targets.items():
        Y = np.array(Y, dtype=float)
        w, b = train_neuron(X, Y)
        pred = (sigmoid(X @ w + b) > 0.5).astype(int)
        print(f"{name:3s}: predictions {pred}  target {Y.astype(int)}  accuracy {np.mean(pred == Y):.0%}")
    """)
    nb.md("XOR never reaches 100%: no single straight line separates its 0s from its 1s. **The fix: stack neurons in layers**, in the next notebook.")

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "What are the four steps of the learning loop, in order?",
         ["Adjust, predict, repeat, measure", "Predict, measure, adjust, repeat", "Measure, predict, repeat, adjust"], 1)
    quiz(nb, N, "With lr = 1.1 on L(w) = (w−3)², what happened?",
         ["It converged very fast", "It crawled slowly", "It overshot and diverged"], 2,
         "Each step multiplies the error by (1 − 2·lr) = −1.2: it grows and flips sign.")
    quiz(nb, N, "In the gradient-descent update w ← w − lr · dL/dw, why the minus sign?",
         ["The gradient points uphill, so we step the opposite way", "To keep w negative", "It is a convention, it could be +"], 0)
    quiz(nb, N, "What does the activation function add to a neuron?",
         ["More inputs", "A non-linearity: it turns the weighted sum into an output", "A bias"], 1,
         "Without non-linear activations, stacked layers collapse into one linear function.")
    quiz(nb, N, "Why can one neuron learn AND but not XOR?",
         ["XOR needs more data", "One neuron draws a single straight line; XOR is not linearly separable",
          "The learning rate was too small"], 1)
    openq(nb, N, "Backpropagation is like a group project with a bad grade. Explain the analogy in your own words.",
              "We trace back, link by link, how much each member (each weight) contributed to the final error. "
              "Each weight is then corrected in proportion to its share of the blame: that share is the gradient.")
    nb.save(notebook_path("L2"))


# =====================================================================
# L3 · Neural networks
# =====================================================================
def build_L3():
    N = "L3"
    nb = NB()
    header(nb, "L3", "Neural networks: from one neuron to many layers",
           "Hidden layers solve XOR, read handwritten digits, and can overfit", 25,
           ["Solve XOR with a small network trained by backpropagation",
            "Count the parameters of a network",
            "Train a network that reads 8×8 handwritten digits",
            "Recognise underfitting and overfitting"],
           "`L3_deck.pptx` (same folder)")
    setup(nb, "sigmoid = lambda z: 1 / (1 + np.exp(-z))")

    nb.md("""
    ## 1 · A layer is a matrix multiplication (slide 27)
    `h = ReLU(W·x + b)`. Let's check the numbers from the slide.
    """)
    nb.code("""
    x = np.array([1, 2])
    W = np.array([[0.5, -1.0], [2.0, 0.3]])
    b = np.array([0.5, -0.6])
    z = W @ x + b
    h = np.maximum(0, z)
    print("z =", z, "  h = ReLU(z) =", h)
    """)

    nb.md("""
    ## 2 · Solving XOR with a hidden layer
    Network: 2 inputs → 4 hidden neurons (tanh) → 1 output (sigmoid).
    Every line below is one of the four boxes of the learning loop.
    """)
    nb.code("""
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    Y = np.array([[0], [1], [1], [0]], dtype=float)

    rng = np.random.default_rng(1)
    W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
    W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)
    lr, losses = 0.5, []

    for step in range(3000):
        # forward
        h = np.tanh(X @ W1 + b1)
        out = sigmoid(h @ W2 + b2)
        loss = np.mean((out - Y) ** 2)
        losses.append(loss)
        # backward (chain rule)
        d_out = 2 * (out - Y) / len(X) * out * (1 - out)
        dW2, db2 = h.T @ d_out, d_out.sum(0)
        d_h = d_out @ W2.T * (1 - h ** 2)
        dW1, db1 = X.T @ d_h, d_h.sum(0)
        # update
        W1 -= lr * dW1; b1 -= lr * db1; W2 -= lr * dW2; b2 -= lr * db2

    print("predictions:", out.round(2).ravel(), " target:", Y.ravel())
    plt.plot(losses); plt.title("XOR network loss"); plt.xlabel("step"); plt.show()
    """)
    nb.code("""
    # What did the network learn? Colour = its prediction over the whole plane.
    g = np.linspace(-0.5, 1.5, 200)
    gx, gy = np.meshgrid(g, g)
    grid = np.c_[gx.ravel(), gy.ravel()]
    pred = sigmoid(np.tanh(grid @ W1 + b1) @ W2 + b2).reshape(gx.shape)
    plt.contourf(gx, gy, pred, levels=20, cmap="RdBu_r", alpha=.7)
    plt.scatter(X[:, 0], X[:, 1], c=Y.ravel(), cmap="RdBu_r", edgecolors="k", s=200)
    plt.title("A curved boundary: something one neuron cannot draw"); plt.show()
    """)

    nb.md("""
    ## 3 · Counting parameters (slide 26)
    A 3-4-4-2 network: weights = 3·4 + 4·4 + 4·2, biases = 4 + 4 + 2.
    """)
    nb.code("""
    def count_params(layers):
        weights = sum(a * b for a, b in zip(layers[:-1], layers[1:]))
        biases = sum(layers[1:])
        return weights, biases, weights + biases

    print("3-4-4-2  →", count_params([3, 4, 4, 2]))
    print("our XOR  →", count_params([2, 4, 1]))
    print("64-32-10 →", count_params([64, 32, 10]), " (the digit reader below)")
    """)

    nb.md("""
    ## 4 · A network that reads handwritten digits
    Each image is 8×8 = 64 numbers between 0 and 16, just like slide 17. The machine never sees a "7", only numbers.
    """)
    nb.code("""
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    from sklearn.neural_network import MLPClassifier

    digits = load_digits()
    fig, axes = plt.subplots(1, 8, figsize=(12, 2))
    for ax, img, lab in zip(axes, digits.images, digits.target):
        ax.imshow(img, cmap="gray_r"); ax.set_title(lab); ax.axis("off")
    plt.show()
    print("The first image as numbers:\\n", digits.images[0].astype(int))
    """)
    nb.code("""
    X_train, X_test, y_train, y_test = train_test_split(
        digits.data / 16, digits.target, test_size=0.3, random_state=0)

    net = MLPClassifier(hidden_layer_sizes=(32,), max_iter=500, random_state=0)
    net.fit(X_train, y_train)
    print(f"accuracy on training images : {net.score(X_train, y_train):.1%}")
    print(f"accuracy on NEW images      : {net.score(X_test, y_test):.1%}")
    """)
    nb.code("""
    # Look at a few predictions on images the network has never seen
    fig, axes = plt.subplots(1, 10, figsize=(14, 2))
    for ax, img, true in zip(axes, X_test[:10], y_test[:10]):
        p = net.predict([img])[0]
        ax.imshow(img.reshape(8, 8), cmap="gray_r"); ax.axis("off")
        ax.set_title(f"{p}", color="green" if p == true else "red")
    plt.show()
    """)
    nb.md("🔧 **Try it:** change `hidden_layer_sizes=(32,)` to `(2,)`, then `(128, 64)`. What happens to the accuracy?")

    nb.md("""
    ## 5 · Underfitting and overfitting (slide 39)
    We fit curves of increasing complexity to 12 noisy points, and test them on new points.
    """)
    nb.code("""
    rng = np.random.default_rng(3)
    xt = np.sort(rng.uniform(0, 1, 12)); yt = np.sin(2 * np.pi * xt) + rng.normal(0, .2, 12)
    xv = np.sort(rng.uniform(0, 1, 50)); yv = np.sin(2 * np.pi * xv) + rng.normal(0, .2, 50)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    xs = np.linspace(0, 1, 200)
    for ax, deg, name in zip(axes, [1, 3, 11], ["Underfit", "Good fit", "Overfit"]):
        coef = np.polyfit(xt, yt, deg)
        tr = np.mean((np.polyval(coef, xt) - yt) ** 2)
        te = np.mean((np.polyval(coef, xv) - yv) ** 2)
        ax.scatter(xt, yt, label="training"); ax.scatter(xv, yv, s=8, alpha=.4, label="new data")
        ax.plot(xs, np.polyval(coef, xs), "r"); ax.set_ylim(-2, 2)
        ax.set_title(f"{name} (degree {deg})\\ntrain error {tr:.3f} · new-data error {te:.3f}")
    axes[0].legend(); plt.show()
    """)

    nb.md("## ✅ Checkpoint")
    quiz(nb, N, "How many parameters does a 3-4-4-2 network have?",
         ["36", "46", "10"], 1, "36 weights + 10 biases = 46.")
    quiz(nb, N, "What does training actually change inside a network?",
         ["The number of layers", "The numbers in the weight matrices and biases", "The input images"], 1)
    quiz(nb, N, "The overfit curve has near-zero training error. Why is it still bad?",
         ["It is too slow", "It memorised the noise and fails on new data", "It has too few parameters"], 1,
         "What matters is the error on data the model has never seen.")
    quiz(nb, N, "Why are GPUs so useful for neural networks?",
         ["They have more memory for images", "A layer is a big matrix multiplication: millions of independent multiply-adds run in parallel",
          "They make the maths exact"], 1)
    openq(nb, N, "The digit network was trained only on these neat 8×8 digits. What could go wrong if we used it on photos of handwriting from your phone?",
              "Distribution shift: the new data (resolution, lighting, style) differs from the training data, so accuracy can collapse. "
              "A model is only as good as the data it learned from.")
    nb.md("""
    ---
    ### 🎉 End of Part I
    You have seen the whole learning engine: **predict → measure the loss → backpropagate → update**.
    In Part II we use *exactly the same engine* to build a machine that **talks**.
    """)
    nb.save(notebook_path("L3"))


if __name__ == "__main__":
    build_L1(); build_L2(); build_L3()
    KEY.save()
