"""Single source of truth for the milestone structure.

Each milestone folder holds three components: <code>_deck.pptx, <code>_notebook.ipynb, <code>_questions.md.
Deck slides are taken (in order) from the Part I deck ("I") or the generated Part II deck ("II"), 1-based.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MILESTONES_DIR = ROOT / "milestones"
PART1_DECK = ROOT / "How Does a Machine Really Learn — UMC Bot × House of AI.pptx"
PART2_DECK = ROOT / "build" / "out" / "part2_full.pptx"

MILESTONES = [
    # code, folder, title, minutes, deck source, slides
    dict(code="00", folder="00_opening", title="Opening", minutes=8,
         src="I", slides=list(range(1, 6))),
    dict(code="L1", folder="01_L1_rules_to_learning", title="From rules to learning", minutes=20,
         src="I", slides=list(range(6, 14)) + [52]),   # + Part I hands-on slide
    dict(code="L2", folder="02_L2_neuron_and_gradient_descent", title="One neuron and gradient descent", minutes=30,
         src="I", slides=list(range(14, 25)) + list(range(31, 39)) + [52]),
    dict(code="L3", folder="03_L3_neural_networks", title="Neural networks", minutes=22,
         src="I", slides=list(range(25, 30)) + [39, 40, 52, 30]),   # hands-on, then the break slide
    dict(code="T1", folder="04_T1_text_becomes_numbers", title="Text becomes numbers", minutes=25,
         src="II", slides=list(range(1, 11))),
    dict(code="T2", folder="05_T2_bigram_model", title="The bigram model: the first machine that talks", minutes=25,
         src="II", slides=list(range(11, 17))),
    dict(code="T3", folder="06_T3_context_to_attention", title="From context to attention", minutes=30,
         src="II", slides=list(range(17, 24))),
    dict(code="T4", folder="07_T4_mini_gpt", title="Mini-GPT", minutes=30,
         src="II", slides=list(range(24, 31))),
    dict(code="99", folder="08_wrap_up_and_debate", title="From mini-GPT to ChatGPT, and debate", minutes=20,
         src="II", slides=list(range(31, 38))),
]
BY_CODE = {m["code"]: m for m in MILESTONES}


def folder(code):
    p = MILESTONES_DIR / BY_CODE[code]["folder"]
    p.mkdir(parents=True, exist_ok=True)
    return p


def notebook_path(code):
    return folder(code) / f"{code}_notebook.ipynb"


def deck_path(code):
    return folder(code) / f"{code}_deck.pptx"


def questions_path(code):
    return folder(code) / f"{code}_questions.md"
