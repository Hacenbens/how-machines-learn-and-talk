"""Cuts the Part I and Part II decks into one chapter deck per milestone (slides kept byte-for-byte).

For each milestone: unzip the source deck, keep only its slides (in the listed order) in <p:sldIdLst>,
filter the section list, drop unreferenced parts with the pptx skill's clean.py, zip, validate.
"""
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from defusedxml import minidom

from milestones import MILESTONES, PART1_DECK, PART2_DECK, deck_path

SK = Path("/home/hacen/.claude/skills/synced/34ce9b41-3f14-4677-99bd-226bf8f94e34_7be255a6-6e4b-48e1-816e-2ec63bd163c1/pptx/scripts")
SRC = {"I": PART1_DECK, "II": PART2_DECK}


def split(m):
    out = deck_path(m["code"])
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "u"
        zipfile.ZipFile(SRC[m["src"]]).extractall(d)
        pres = d / "ppt" / "presentation.xml"
        dom = minidom.parseString(pres.read_bytes())
        lst = dom.getElementsByTagName("p:sldIdLst")[0]
        ids = [n for n in lst.childNodes if n.nodeType == n.ELEMENT_NODE]
        keep = [ids[i - 1] for i in m["slides"]]
        for n in ids:
            lst.removeChild(n)
        for n in keep:
            lst.appendChild(n)
        kept_ids = [n.getAttribute("id") for n in keep]

        # sections: keep only kept slides; drop empty sections; drop the list if order no longer matches
        for sec_lst in dom.getElementsByTagName("p14:sectionLst"):
            order = []
            for sec in list(sec_lst.getElementsByTagName("p14:section")):
                for ref in list(sec.getElementsByTagName("p14:sldId")):
                    if ref.getAttribute("id") in kept_ids:
                        order.append(ref.getAttribute("id"))
                    else:
                        ref.parentNode.removeChild(ref)
                if not sec.getElementsByTagName("p14:sldId"):
                    sec_lst.removeChild(sec)
            if order != kept_ids:
                ext = sec_lst.parentNode
                ext.parentNode.removeChild(ext)
        pres.write_bytes(dom.toxml(encoding="UTF-8"))

        subprocess.run([sys.executable, SK / "clean.py", d], check=True, capture_output=True)
        out.unlink(missing_ok=True)
        subprocess.run(["zip", "-XrDyq", out, "."], cwd=d, check=True)
    r = subprocess.run([sys.executable, SK / "office" / "validate.py", out, "--original", SRC[m["src"]]],
                       capture_output=True, text=True)
    status = "OK" if "PASSED" in r.stdout else "VALIDATION FAILED\n" + r.stdout[-1500:] + r.stderr[-800:]
    print(f"{out.relative_to(out.parents[2])}: {len(m['slides'])} slides · {status}")
    return "PASSED" in r.stdout


if __name__ == "__main__":
    ok = all([split(m) for m in MILESTONES])
    sys.exit(0 if ok else 1)
