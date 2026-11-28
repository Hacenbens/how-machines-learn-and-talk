"""Collects every question while notebooks are built, then writes one questions sheet per milestone.

Sheet layout: questions first (printable / shareable with students), answers at the end (for presenters).
"""
import json
from pathlib import Path

from milestones import BY_CODE, questions_path

_STORE = Path(__file__).with_name(".questions.json")


class _Key:
    def __init__(self):
        self.data = json.loads(_STORE.read_text()) if _STORE.exists() else {}
        self._reset = set()

    def _list(self, code):
        if code not in self._reset:          # rebuilding a milestone replaces its questions
            self.data[code] = []
            self._reset.add(code)
        return self.data[code]

    def add(self, code, q, options, answer_idx, explain=""):
        self._list(code).append({"kind": "mcq", "q": q, "options": options, "a": answer_idx, "why": explain})

    def add_open(self, code, q, answer, label="Open question"):
        self._list(code).append({"kind": "open", "q": q, "answer": answer, "label": label})

    def save(self):
        _STORE.write_text(json.dumps(self.data, indent=1, ensure_ascii=False))
        for code, items in self.data.items():
            m = BY_CODE[code]
            mcq = [x for x in items if x["kind"] == "mcq"]
            opn = [x for x in items if x["kind"] == "open"]
            L = [f"# {code} · {m['title']} · Questions", "",
                 "*How does the machine learn and talk?* · UMC Bot × House of AI", ""]
            if mcq:
                L += ["These checkpoint questions also appear, clickable, at the end of the notebook.", "",
                      "## Checkpoint questions", ""]
                for i, x in enumerate(mcq, 1):
                    L.append(f"**{i}. {x['q']}**")
                    L.append("")
                    L += [f"- {chr(65 + j)}) {o}" for j, o in enumerate(x["options"])]
                    L.append("")
            if opn:
                L += [f"## {'Discussion' if code == '99' else 'Think about it'}", ""]
                for i, x in enumerate(opn, 1):
                    L += [f"**{x['label']} {i}.** {x['q']}", ""]
            L += ["---", "", "## Answers (presenters)", ""]
            for i, x in enumerate(mcq, 1):
                why = f" · {x['why']}" if x["why"] else ""
                L.append(f"{i}. **{chr(65 + x['a'])}) {x['options'][x['a']]}**{why}")
            if mcq:
                L.append("")
            for i, x in enumerate(opn, 1):
                L += [f"**{x['label']} {i}:** {x['answer']}", ""]
            p = questions_path(code)
            p.write_text("\n".join(L), encoding="utf-8")
            print("wrote", p.relative_to(p.parents[2]))


KEY = _Key()
