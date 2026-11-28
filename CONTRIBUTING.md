# Contributing: presenters and maintainers

This file is for the people **running** or **editing** the workshop. Attendees should read the [README](README.md) instead.

## Contents

- [For presenters](#for-presenters)
  - [Documents](#documents)
  - [Before the session (checklist)](#before-the-session-checklist)
  - [During the session](#during-the-session)
- [For maintainers](#for-maintainers)
  - [Repository layout](#repository-layout)
  - [How the material is generated](#how-the-material-is-generated)
  - [Where to make a change](#where-to-make-a-change)
  - [Build and test commands](#build-and-test-commands)
  - [Conventions](#conventions)

---

## For presenters

### Documents

| Document | What's in it |
|---|---|
| [`facilitator/run_of_show.md`](facilitator/run_of_show.md) | minute-by-minute timing, what to cut if running late |
| `milestones/*/<code>_questions.md` | every checkpoint answer with a short explanation (bottom of each sheet) and talking points for the open and debate questions |
| Speaker notes in every chapter deck | what to say, worked numbers to check live, and reminders (e.g. "replace the QR code") |
| [Original Part I deck](<How Does a Machine Really Learn — UMC Bot × House of AI.pptx>) | the full deck that the L1–L3 chapters are cut from. Slides 41–54 (old LLM section, debate, thank you) are replaced by T1–T4 and the wrap-up chapter |
| [`sources/chatgpt_build_gpt_from_scratch_summary.md`](sources/chatgpt_build_gpt_from_scratch_summary.md) | the "Build GPT From Scratch" milestones (Karpathy-based) that Part II follows |

### Before the session (checklist)

- [ ] **Host the notebooks** on GitHub or Google Drive and make one link per notebook. A GitHub file opens in Colab at
      `https://colab.research.google.com/github/<user>/<repo>/blob/main/milestones/<folder>/<code>_notebook.ipynb`.
- [ ] **Put the links or QR codes on the hands-on slides.** For T1–T4, replace the dashed box on the last slide of each chapter.
      For L1–L3, replace the QR code on the "Practice in Google Colab" slide (it still points to the Colab home page).
      Then also edit the source decks (see [Where to make a change](#where-to-make-a-change)) so a rebuild keeps them.
- [ ] **Run `T4_notebook` once in Colab on a T4 GPU**, top to bottom, and note the final validation loss and time. Expected:
      about 1.6–1.8 in a few minutes. The CPU fallback reached 1.87 in about 2 minutes. The slides say "~1.7": correct them if needed.
- [ ] **Check the room's internet.** Each T notebook downloads Tiny Shakespeare (1 MB), and T1 installs `tiktoken`.
- [ ] **Install the deck fonts** on the presenting laptop: Space Grotesk, Inter, JetBrains Mono (free Google Fonts).
- [ ] Decide whether to share the questions sheets. If you do, cut off the **Answers** section first.

### During the session

- Rhythm for every milestone: **chapter deck → notebook → checkpoint quiz → 1-minute debrief** using the questions sheet.
- During the break, open `T4_notebook` and switch the runtime to a GPU. In T4, **start training first** and explain the
  architecture slides while it runs.
- If T4 can't get a GPU, run it on the presenter laptop and project it, or lower `max_iters`.
- If you're running late, see "If you are running late" in the [run of show](facilitator/run_of_show.md).

---

## For maintainers

### Repository layout

```
BuildingLlmFromScratch/
├── README.md                     attendee guide
├── CONTRIBUTING.md               this file
├── milestones/                   GENERATED: one folder per milestone (deck · notebook · questions)
├── facilitator/run_of_show.md    presenter guide (hand-written)
├── sources/                      source material for Part II (hand-written)
├── How Does a Machine Really Learn — UMC Bot × House of AI.pptx   original Part I deck (source)
└── build/
    ├── milestones.py             milestone list: folders, titles, which slides go in which chapter
    ├── nb_utils.py               notebook writer + quiz widget injected into every notebook
    ├── answer_key.py             collects questions while notebooks are built → *_questions.md
    ├── build_part1.py            L1–L3 notebooks and questions
    ├── build_part2.py            T1–T4 notebooks, questions, debate prompts
    ├── build_deck.js             full Part II deck (pptxgenjs) → build/out/part2_full.pptx
    ├── split_decks.py            cuts both decks into chapter decks and validates them
    ├── run_tests.py              executes every notebook
    ├── assets/                   logos and artwork taken from the Part I deck
    ├── .venv/  node_modules/  out/   local tooling (not needed by attendees)
```

### How the material is generated

```mermaid
flowchart LR
    M["milestones.py"] --> P1 & P2 & SP
    P1["build_part1.py"] --> NB1["L1–L3 notebooks"]
    P2["build_part2.py"] --> NB2["T1–T4 notebooks"]
    P1 & P2 --> AK["answer_key.py"] --> Q["*_questions.md"]
    DJ["build_deck.js"] --> FULL["out/part2_full.pptx"]
    ORIG["Part I deck (original)"] --> SP["split_decks.py"]
    FULL --> SP --> CD["chapter decks *_deck.pptx"]
    NB1 & NB2 --> RT["run_tests.py"]
```

Everything under `milestones/` is **generated**. Never edit it by hand: the next build overwrites it.

### Where to make a change

| To change… | Edit |
|---|---|
| a milestone's folder name, title, or which slides go in its chapter | [`build/milestones.py`](build/milestones.py) |
| an L1–L3 notebook or its questions | [`build/build_part1.py`](build/build_part1.py) |
| a T1–T4 notebook, its questions, or the debate prompts | [`build/build_part2.py`](build/build_part2.py) |
| a Part II slide (T1–T4, wrap-up) | [`build/build_deck.js`](build/build_deck.js) |
| a Part I slide | the original Part I `.pptx` in PowerPoint, then re-run `split_decks.py` |
| the quiz widget or the notebook header | [`build/nb_utils.py`](build/nb_utils.py) |
| the layout of the questions sheets | [`build/answer_key.py`](build/answer_key.py) |

Adding a question: call `quiz(nb, N, question, options, correct_index, explanation)` or `openq(nb, N, question, answer)`
in the builder. It then appears both in the notebook and in the questions sheet.

### Build and test commands

```bash
cd build
./.venv/bin/python build_part1.py && ./.venv/bin/python build_part2.py   # notebooks + questions sheets
NODE_PATH=$PWD/node_modules node build_deck.js                          # full Part II deck → build/out/
./.venv/bin/python split_decks.py                                       # chapter decks (each one validated)
MPLBACKEND=Agg ./.venv/bin/python run_tests.py                          # run every notebook (fast mode, ~1 min)
FULL=1 MPLBACKEND=Agg ./.venv/bin/python run_tests.py T                 # full-length training runs (~3 min on CPU)
```

Fast mode shortens training loops (`max_iters`, `eval_iters`) for the test run only. The notebooks themselves are unchanged.

First-time setup of the tooling:

```bash
cd build
python3 -m venv .venv
./.venv/bin/pip install --index-url https://download.pytorch.org/whl/cpu torch
./.venv/bin/pip install nbformat nbclient ipykernel matplotlib numpy scikit-learn tiktoken defusedxml lxml python-pptx pillow
./.venv/bin/python -m ipykernel install --user --name wsvenv
npm install pptxgenjs
```

`split_decks.py` and `build_deck.js` use the scripts of the `pptx` skill (`clean.py`, `validate.py`, `apply_theme.js`).
Their path is set at the top of each file.

### Conventions

- **Notebooks are self-contained.** Each one has its own setup cell and downloads its data, so it can be opened alone in Colab.
- **Beginner-first.** Mostly run-and-observe, with 🔧 "try it" cells. Every notebook ends with ✅ checkpoint quizzes and one 💬 open question.
- **Numbers must be real.** Any figure on a slide or in a question (losses, accuracies, parameter counts) should come from an
  actual notebook run. Re-check after changing hyperparameters.
- **Deck style** matches the Part I deck: navy `0B0A3C`, cyan `5CD3FF`, yellow `FFC857`, indigo `4338CA`; Space Grotesk for
  headings, Inter for body text, JetBrains Mono for code; every slide has speaker notes.
- **File names** inside a milestone folder are `<code>_deck.pptx`, `<code>_notebook.ipynb`, `<code>_questions.md`.
