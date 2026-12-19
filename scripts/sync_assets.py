"""Copy the figures and book bibliographies used by the lecture decks.

Sources
-------
- The py4abm book: chapter 1, 2 and 4 figures, diagrams, GIFs, and its .bib files.
- The 2025 course repo (``abmind-community/course-2025``, lecture 03 images).
- Old PowerPoint decks from 2024/2025 (selected research figures only).

Every source is optional: missing sources are reported and skipped, so the
script can be rerun on a machine that only has the book checked out.

Raster images whose long edge exceeds ``MAX_EDGE`` are downscaled, and a
destination ending in ``.jpg`` is re-encoded as JPEG. This needs Pillow::

    uv run --with pillow python scripts/sync_assets.py \
        --book ../py4abm \
        --course2025 /path/to/course-2025 \
        --pptx2024 ".../L1_ABM_introduction.pptx" \
        --pptx2025 ".../Agent-based-Modelling-Introduction-for-Complete-Beginners.pptx"
"""

from __future__ import annotations

import argparse
import io
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MAX_EDGE = 1600  # px; slides are 1920x1080 and images never fill the full width

# destination path (relative to repo root) -> path relative to the book root
BOOK_FILES = {
    "references/01_why_abm.bib": "references/01_why_abm.bib",
    "references/02_abm_elements.bib": "references/02_abm_elements.bib",
    "lecture_03/img/schelling.gif": "images/schelling.gif",
    "lecture_03/img/boids.gif": "images/boids.gif",
    "lecture_03/img/fig-agent-dimensions.png": "images/fig-agent-dimensions.png",
    "lecture_03/img/fig-workflow-cycle.png": "images/fig-workflow-cycle.png",
    "lecture_03/img/fig-schelling.png": "chapters/01_why_abm_files/figure-html/fig-schelling-output-1.png",
    "lecture_03/img/fig-avg-lie.png": "chapters/01_why_abm_files/figure-html/fig-avg-lie-output-1.png",
    "lecture_03/img/fig-network-race.png": "chapters/01_why_abm_files/figure-html/fig-network-race-output-1.png",
    "lecture_03/img/fig-tipping.png": "chapters/01_why_abm_files/figure-html/fig-tipping-output-1.png",
    "lecture_03/img/fig-ode-vs-abm.png": "chapters/01_why_abm_files/figure-html/fig-ode-vs-abm-output-1.png",
    "lecture_03/img/fig-environments.png": "chapters/02_abm_elements_files/figure-html/fig-environments-output-1.png",
    "lecture_03/img/fig-rule-pyramid.png": "chapters/02_abm_elements_files/figure-html/fig-rule-pyramid-output-1.png",
    "lecture_03/img/fig-highstreet-layout.png": "chapters/02_abm_elements_files/figure-html/fig-highstreet-layout-output-1.png",
    "lecture_03/img/fig-emergent-scenarios.png": "chapters/02_abm_elements_files/figure-html/fig-emergent-scenarios-output-1.png",
    # chapter 4 figures, used by the research-design deck (index-40-design-zh)
    "lecture_03/img/fig-wealth-distribution.png": "chapters/images/04_3_FinalWealthDistribution.png",
    "lecture_03/img/fig-virus-baseline.png": "chapters/images/04_3_Baseline Case.png",
    "lecture_03/img/fig-virus-high-spread.png": "chapters/images/04_3_scenario_high_transmission.png",
}

COURSE2025_FILES = {
    "lecture_03/img/ising-lattice.svg": "lecture_03/slide/img/2D_ising_model_on_lattice.svg",
    "lecture_03/img/cn-yang.jpg": "lecture_03/slide/img/cny.png",
    "lecture_03/img/jim-gray-4th-paradigm.png": "lecture_03/slide/img/500px-JimGray4thParadigm.png",
    "lecture_03/img/segregation-chicago.jpg": "lecture_03/slide/img/seg_chicago.jpg",
}

# members inside the pptx zips
PPTX2024_FILES = {
    "lecture_03/img/longhouse-valley-a.png": "ppt/media/image7.png",
    "lecture_03/img/longhouse-valley-b.png": "ppt/media/image8.png",
    "lecture_03/img/lim2007-map.jpg": "ppt/media/image12.png",
    "lecture_03/img/liu2007-chans.jpg": "ppt/media/image17.png",
}
PPTX2025_FILES = {
    "lecture_03/img/seara2025.jpeg": "ppt/media/image-18-1.jpeg",
}


def write_asset(dest: Path, data: bytes) -> None:
    """Write bytes to ``dest``; shrink and re-encode raster images when needed."""
    if dest.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        dest.write_bytes(data)  # .bib, .svg, .gif: copy as is
        return
    im = Image.open(io.BytesIO(data))
    if max(im.size) > MAX_EDGE:
        im.thumbnail((MAX_EDGE, MAX_EDGE))
    if dest.suffix.lower() in {".jpg", ".jpeg"}:
        im.convert("RGB").save(dest, "JPEG", quality=82, optimize=True)
    else:
        im.save(dest, optimize=True)


def sync(label: str, mapping: dict[str, str], reader) -> None:
    """Copy each mapping entry using ``reader(member) -> bytes | None``."""
    for dest_rel, member in mapping.items():
        data = reader(member)
        if data is None:
            print(f"[miss] {label}: {member}")
            continue
        dest = ROOT / dest_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        write_asset(dest, data)
        print(f"[ok]   {dest_rel}  <-  {label}:{member}")


def sync_dir(label: str, root: Path | None, mapping: dict[str, str]) -> None:
    if root is None or not root.exists():
        print(f"[skip] {label}: source not found ({root})")
        return
    sync(label, mapping, lambda rel: (root / rel).read_bytes() if (root / rel).exists() else None)


def sync_pptx(label: str, pptx: Path | None, mapping: dict[str, str]) -> None:
    if pptx is None or not pptx.exists():
        print(f"[skip] {label}: pptx not found ({pptx})")
        return
    with zipfile.ZipFile(pptx) as zf:
        names = set(zf.namelist())
        sync(label, mapping, lambda m: zf.read(m) if m in names else None)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--book", type=Path, default=ROOT.parent / "py4abm")
    parser.add_argument("--course2025", type=Path, default=None)
    parser.add_argument("--pptx2024", type=Path, default=None)
    parser.add_argument("--pptx2025", type=Path, default=None)
    args = parser.parse_args()

    sync_dir("book", args.book, BOOK_FILES)
    sync_dir("course-2025", args.course2025, COURSE2025_FILES)
    sync_pptx("pptx-2024", args.pptx2024, PPTX2024_FILES)
    sync_pptx("pptx-2025", args.pptx2025, PPTX2025_FILES)


if __name__ == "__main__":
    main()
