"""Tiny helper to write Jupyter notebooks from Python lists of cells.

Usage in a builder:  nb = NB(); nb.md("..."); nb.code("..."); nb.save("path.ipynb")
"""
import json
import textwrap
from pathlib import Path

# Quiz helper injected into the setup cell of every notebook (self-contained for Colab).
QUIZ_HELPER = r'''
# ---- Quiz helper (just run this cell) ----
def quiz(question, options, answer, explain=""):
    """Multiple-choice checkpoint. `answer` is the index of the right option."""
    try:
        import ipywidgets as w
        from IPython.display import display
        rb = w.RadioButtons(options=options, value=None, layout={"width": "max-content"})
        btn = w.Button(description="Check", button_style="primary")
        out = w.Output()
        def check(_):
            out.clear_output()
            with out:
                if rb.value is None:
                    print("Pick an answer first.")
                elif options.index(rb.value) == answer:
                    print("✅ Correct! " + explain)
                else:
                    print("❌ Not quite. Re-read the cells above and try again.")
        btn.on_click(check)
        display(w.HTML(f"<b>{question}</b>"), rb, btn, out)
    except Exception:
        print(question)
        for i, o in enumerate(options):
            print(f"  {chr(65 + i)}) {o}")
'''.strip()


def _src(s: str):
    s = textwrap.dedent(s).strip("\n")
    lines = s.split("\n")
    return [l + "\n" for l in lines[:-1]] + [lines[-1]]


class NB:
    def __init__(self):
        self.cells = []

    def md(self, s):
        self.cells.append({"cell_type": "markdown", "metadata": {}, "source": _src(s)})

    def code(self, s):
        self.cells.append({"cell_type": "code", "metadata": {}, "execution_count": None,
                           "outputs": [], "source": _src(s)})

    def quiz(self, question, options, answer, explain=""):
        self.code(f"quiz({question!r},\n     {options!r},\n     answer={answer},\n     explain={explain!r})")

    def open_q(self, question, answer):
        """Open question with a collapsible answer."""
        self.md(f"**💬 {question}**\n\n<details><summary>Show a possible answer</summary>\n\n{answer}\n\n</details>")

    def save(self, path):
        nb = {
            "cells": self.cells,
            "metadata": {
                "colab": {"provenance": []},
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python"},
                "accelerator": "GPU",
            },
            "nbformat": 4, "nbformat_minor": 5,
        }
        for i, c in enumerate(nb["cells"]):
            c["id"] = f"c{i:03d}"
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
        print("wrote", path, len(self.cells), "cells")


def header(nb, code, title, subtitle, minutes, goals, slides):
    goals_md = "\n".join(f"- {g}" for g in goals)
    nb.md(f"# {code} · {title}\n"
          f"### *How does the machine learn and talk?* · UMC Bot × House of AI\n\n"
          f"**{subtitle}**\n\n"
          f"⏱️ About **{minutes} minutes** · 🖥️ Run each cell with **Shift + Enter** · 📊 Slides: {slides}\n\n"
          f"**By the end of this notebook you can:**\n{goals_md}\n\n"
          "> Legend: ▶️ **Run**, just execute it · 🔧 **Try it**, change a number and re-run · "
          "✅ **Checkpoint**, a quick quiz")
    nb.md("## ▶️ Setup\nRun this cell first. It loads the tools and the quiz helper.")
