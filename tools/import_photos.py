#!/usr/bin/env python3
"""Import the official exam photos and write site/species.json.

The photos are the ones shown at the exam for species recognition, one folder per
official list (Allegato 2a velenosi, 2b tossici, 2c commestibili). They are used
with permission. tools/photos.tsv maps every file to its species and author
(the author is the name stamped on the photo).
tools/recognition.json holds the hand-curated recognition traits of every species
with photos (cap, gills, stem, ring, volva, spore print, flesh, habitat, season),
each with its sources; they are copied into species.json as "traits".

Usage: python3 tools/import_photos.py PHOTO_DIR
PHOTO_DIR is searched recursively; file names must be unique in it.
Needs Pillow. Rewrites site/photos/ from scratch. Exits non-zero on any problem.
"""
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SPECIES_TSV = ROOT / "tools" / "species.tsv"
PHOTOS_TSV = ROOT / "tools" / "photos.tsv"
RECOGNITION_JSON = ROOT / "tools" / "recognition.json"
QUESTIONS_JSON = ROOT / "site" / "questions.json"
OUT_JSON = ROOT / "site" / "species.json"
OUT_DIR = ROOT / "site" / "photos"

SOURCE = "Foto ufficiali del test d'esame"
LICENSE = "Usata con il permesso degli autori"
MAX_SIDE = 900
QUALITY = 82
IMAGE_EXT = {".jpg", ".jpeg", ".png"}
EDIBILITY = ("commestibile", "non commestibile", "sospetto", "tossico", "mortale")
LIST_EDIBILITY = {"2a": "mortale", "2b": "tossico", "2c": "commestibile"}

# Original files never to use, with the reason. Better no photo than a wrong one.
PHOTO_SKIP = {
    "Boletus edulis 5.jpg": "same photo as Boletus edulis 1.jpg",
    "Boletus edulis 7.jpg": "same photo as Boletus edulis 2.jpg",
    "Boletus edulis 8.JPG": "same photo as Boletus edulis 3.JPG",
    "Inocybe fastigiata 7.JPG": "same photo as Inocybe fastigiata 4.JPG",
}

# Recognition traits, in display order. Every species with photos needs all of them.
TRAITS = ("cappello", "imenoforo", "gambo", "anello", "volva", "sporata", "carne", "habitat", "periodo")
# Allowed trait sources: website host -> name shown in the app. A source can also be
# "PDF:<question id>" (an exam question) or OWNER (checked by the site owner).
SOURCE_NAMES = {
    "it.wikipedia.org": "Wikipedia (it)",
    "en.wikipedia.org": "Wikipedia (en)",
    "www.first-nature.com": "First Nature",
    "www.mycodb.fr": "MycoDB",
    "ambiente.regione.emilia-romagna.it": "Regione Emilia-Romagna",
    "www.iris.sssup.it": "Scuola Sant'Anna Pisa, La risorsa fungo in Alta Val di Vara",
    "www.monaconatureencyclopedia.com": "Monaco Nature Encyclopedia",
    "mycocharentes.fr": "Société Mycologique de Charente",
    "www.mycocharentes.fr": "Société Mycologique de Charente",
    "boletales.com": "Boletales.com",
    "www.ameronlus.it": "AMER, Rivista di Micologia Romana",
    "www.cittametropolitana.me.it": "Città Metropolitana di Messina",
    "www.ambientebio.it": "AMB Gruppo di Saronno",
    "mushrooms.linnaeus.naturalis.nl": "Naturalis",
    "www.mushroomexpert.com": "MushroomExpert",
    "www.funghiitaliani.it": "AMINT, Funghi in Italia",
    "svampguiden.com": "Svampguiden",
    "www.svampguiden.com": "Svampguiden",
}
OWNER = "CURATORE"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def read_tsv(path):
    lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def split(value):
    return [] if value == "-" else [v.strip() for v in value.split(",") if v.strip()]


def read_species(problems):
    rows = read_tsv(SPECIES_TSV)
    names = {r["name"] for r in rows}
    out = []
    for r in rows:
        name, lst, edibility = r["name"], r["list"], r["edibility"]
        if edibility not in EDIBILITY:
            problems.append(f"{name}: bad edibility {edibility!r}")
        if lst != "-" and LIST_EDIBILITY.get(lst) != edibility:
            problems.append(f"{name}: list {lst} needs edibility {LIST_EDIBILITY.get(lst)!r}, not {edibility!r}")
        lookalikes = split(r["lookalike"])
        for n in lookalikes:
            if n not in names or n == name:
                problems.append(f"{name}: bad look-alike {n!r}")
        out.append({
            "id": slug(name),
            "name": name,
            "current": "" if r["current"] == "-" else r["current"],
            "list": "" if lst == "-" else lst,
            "topic": "" if r["topic"] == "-" else r["topic"],
            "common": "" if r["common"] == "-" else r["common"],
            "lookalikes": [slug(n) for n in lookalikes],
            "aliases": split(r["aliases"]),
            "edibility": edibility,
            "note": "" if r["note"] == "-" else r["note"],
            "photos": [],
        })
    return out


def read_traits(species, problems):
    """Add "traits" and "traitSources" to every species with photos."""
    data = json.loads(RECOGNITION_JSON.read_text(encoding="utf-8"))
    question_ids = {q["id"] for q in json.loads(QUESTIONS_JSON.read_text(encoding="utf-8"))}
    by_name = {s["name"]: s for s in species}
    for name in data:
        if name not in by_name:
            problems.append(f"recognition.json: unknown species {name!r}")
    for sp in species:
        if not sp["photos"]:
            if sp["name"] in data:
                problems.append(f"recognition.json: {sp['name']} has no photos")
            continue
        sp["traits"], sp["traitSources"] = [], []
        entry = data.get(sp["name"])
        if not entry:
            problems.append(f"recognition.json: no traits for {sp['name']}")
            continue
        urls = []  # web sources, numbered in order of first use
        for key in TRAITS:
            t = entry.get(key) or {}
            text, sources = (t.get("text") or "").strip(), t.get("sources") or []
            if not text or not sources:
                problems.append(f"recognition.json: {sp['name']} {key}: text and sources needed")
                continue
            refs, questions, owner = [], [], False
            for src in sources:
                if src == OWNER:
                    owner = True
                elif src.startswith("PDF:"):
                    if src[4:] not in question_ids:
                        problems.append(f"recognition.json: {sp['name']} {key}: unknown question {src}")
                    questions.append(src[4:])
                elif urlparse(src).scheme == "https" and urlparse(src).hostname in SOURCE_NAMES:
                    if src not in urls:
                        urls.append(src)
                    refs.append(urls.index(src) + 1)
                else:
                    problems.append(f"recognition.json: {sp['name']} {key}: source not allowed {src!r}")
            # refs: numbers in traitSources; questions: exam question ids; owner: checked by the site owner
            trait = {"key": key, "text": text, "refs": refs}
            if questions:
                trait["questions"] = questions
            if owner:
                trait["owner"] = True
            sp["traits"].append(trait)
        sp["traitSources"] = [{"name": SOURCE_NAMES[urlparse(u).hostname], "url": u} for u in urls]


def find_files(photo_dir, problems):
    files = {}
    for path in sorted(photo_dir.rglob("*")):
        if path.is_file() and path.suffix.lower() in IMAGE_EXT:
            if path.name in files:
                problems.append(f"file name used twice: {path} and {files[path.name]}")
            files[path.name] = path
    return files


def save(src, dest):
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
        im.save(dest, "JPEG", quality=QUALITY, optimize=True, progressive=True)  # no EXIF


def main(photo_dir):
    problems = []
    species = read_species(problems)
    by_name = {s["name"]: s for s in species}
    files = find_files(Path(photo_dir), problems)
    photos = read_tsv(PHOTOS_TSV)

    listed = set()
    for p in photos:
        f, sp, author = p["file"], by_name.get(p["species"]), p["author"].strip()
        listed.add(f)
        if f in PHOTO_SKIP:
            problems.append(f"{f} is in PHOTO_SKIP and in photos.tsv")
        if f not in files:
            problems.append(f"{f}: not found in {photo_dir}")
        if not sp:
            problems.append(f"{f}: unknown species {p['species']!r}")
        elif not sp["list"]:
            problems.append(f"{f}: {sp['name']} is not in an official list")
        if not author or author == "-":
            problems.append(f"{f}: no author")
    for f in files:
        if f not in listed and f not in PHOTO_SKIP:
            problems.append(f"{f}: not in photos.tsv nor in PHOTO_SKIP")
    if problems:
        for p in problems:
            print("PROBLEM", p, file=sys.stderr)
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.jpg"):
        old.unlink()
    for p in photos:
        sp = by_name[p["species"]]
        name = f"{sp['id']}-{len(sp['photos']) + 1}.jpg"
        save(files[p["file"]], OUT_DIR / name)
        sp["photos"].append({"author": p["author"].strip(), "source": SOURCE, "license": LICENSE,
                             "original": p["file"], "file": f"photos/{name}"})

    read_traits(species, problems)
    if problems:
        for p in problems:
            print("PROBLEM", p, file=sys.stderr)
        return 1
    missing = [s["name"] for s in species if s["list"] and not s["photos"]]
    OUT_JSON.write_text(json.dumps(species, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(len(s["photos"]) for s in species)
    print(f"{n} photos, {sum(1 for s in species if s['photos'])} species with photos", file=sys.stderr)
    for name in missing:
        print("PROBLEM no photo for listed species", name, file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
