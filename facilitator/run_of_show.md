# Run of show: "How does the machine learn and talk?" (3 h 30)

Audience: general university students. Presenters: Zerbita Mehdi Bidjed, Bensaad Elhacen.
Every milestone lives in `milestones/<folder>/` with its **deck**, **notebook** and **questions sheet**.
Rhythm: **chapter deck → notebook → checkpoint quiz (end of notebook) → 1-minute debrief using the questions sheet**.

| Time | Milestone | Open | Notes |
|---|---|---|---|
| 0:00 | 00 · Opening | `00_deck.pptx` | Ask everyone to open Colab and sign in **now** |
| 0:08 | L1 · From rules to learning | `L1_deck` → `L1_notebook` | Cut the history timeline to 2 minutes |
| 0:28 | L2 · One neuron and gradient descent | `L2_deck` → `L2_notebook` | Do the backprop example by hand, then show the same numbers in the notebook |
| 0:58 | L3 · Neural networks | `L3_deck` → `L3_notebook` | The deck ends on the break slide |
| 1:20 | ☕ Break (10 min) | | Open `T4_notebook` and set the runtime to a T4 GPU |
| 1:30 | T1 · Text becomes numbers | `T1_deck` → `T1_notebook` | The deck opens Part II (recap + roadmap). The tiktoken cell needs internet |
| 1:55 | T2 · The bigram model | `T2_deck` → `T2_notebook` | Key numbers: 4.17 → ≈2.45 |
| 2:20 | T3 · From context to attention | `T3_deck` → `T3_notebook` | Key numbers: one head ≈2.36 vs bigram ≈2.48 |
| 2:50 | T4 · Mini-GPT | `T4_deck` → `T4_notebook` | **Start training first**, explain the slides while it runs |
| 3:15 | 99 · Wrap-up and debate | `99_deck` + `99_questions.md` | The debate prompts and their talking points are in the questions sheet |

## If you are running late
- L1: skip section 4 of the notebook and the 🔧 cell.
- L3: skip section 5 (overfitting), and just show the "Underfitting and overfitting" slide instead.
- T1: skip section 4 (tiktoken) and show the "Characters, words or sub-words?" slide instead.
- T3: skip section 7 (causality proof).
- T4: never skip training. Shorten the explanations instead, and cut to `max_iters = 1500` if the GPU is slow.

## Before the session (checklist)
- [ ] Put the `milestones/` folder on GitHub (or Google Drive) and make one link per notebook. A GitHub file opens in Colab at
      `https://colab.research.google.com/github/<user>/<repo>/blob/main/milestones/<folder>/<code>_notebook.ipynb`.
- [ ] Put each notebook's QR code or link on the hands-on slide of its chapter deck. For T1–T4, replace the dashed box.
      For L1–L3, replace the QR code on the "Practice in Google Colab" slide (it still points to the Colab home page).
- [ ] Run `T4_notebook` once in Colab on a T4 GPU, top to bottom, and note the final validation loss and time (they are expected
      to be about 1.6–1.8 and a few minutes; the CPU fallback reached 1.87 in about 2 minutes). If Colab GPUs are scarce,
      run it on the presenter laptop and project it.
- [ ] Check that the room has internet: every T notebook downloads Tiny Shakespeare (1 MB) on first run.
- [ ] Fonts: the decks use Space Grotesk, Inter and JetBrains Mono (free Google Fonts). Install them on the presenting laptop.
- [ ] Optional: print or share the `*_questions.md` sheets. The answers are at the bottom of each sheet, so cut them off
      before sharing with students.
