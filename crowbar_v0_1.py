#!/usr/bin/env python3
"""
Cognitive Crowbar v0.1

Local, mechanism-based reflection tool for exploring patterns in text and
recording self-authored descriptions of associated internal states.

- No AI, no network calls
- No diagnosis, typing, or inference
- Uses only standard library
"""

import argparse
import json
import textwrap
from pathlib import Path
from collections import Counter


# ---------------- Utility ---------------- #

def read_text_files(input_dir: Path):
    """
    Yield (path, text) pairs for all .txt and .md files under input_dir.
    """
    for path in input_dir.rglob("*"):
        if path.suffix.lower() in {".txt", ".md"} and path.is_file():
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if text.strip():
                yield path, text


def simple_chunk(text: str, max_len: int = 800):
    """
    Naive chunker:
    - Split on double newlines
    - Trim whitespace
    - Truncate very long blocks with ellipsis
    """
    chunks = []
    for block in text.split("\n\n"):
        block = block.strip()
        if not block:
            continue
        if len(block) > max_len:
            block = block[:max_len] + " ..."
        chunks.append(block)
    return chunks


def basic_metrics(chunk: str):
    """
    Compute simple metrics for a text chunk.
    These are not psychological; they are purely mechanical text properties.
    """
    words = chunk.split()
    unique = set(words)
    return {
        "length_chars": len(chunk),
        "word_count": len(words),
        "unique_words": len(unique),
        "type_token_ratio": len(unique) / len(words) if words else 0.0,
    }


def print_wrapped(text: str, width: int = 80):
    print(textwrap.fill(text, width=width))


# ---------------- Commands ---------------- #

def cmd_init(args):
    """
    Stage 1: pattern sampling.

    Reads all .txt/.md files in --input, extracts chunks, scores them using a
    very simple "entropy-ish" metric (type-token ratio), and writes a few
    representative high- and low-entropy examples into pattern_samples.json.
    """
    input_dir = Path(args.input).expanduser().resolve()
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Input directory does not exist or is not a directory: {input_dir}")
        return

    scored_chunks = []

    for path, text in read_text_files(input_dir):
        for chunk in simple_chunk(text):
            metrics = basic_metrics(chunk)
            entropy_score = metrics["type_token_ratio"]
            scored_chunks.append({
                "source_file": str(path),
                "text": chunk,
                "metrics": metrics,
                "entropy_score": entropy_score,
            })

    if not scored_chunks:
        print("No suitable text chunks found in the input directory.")
        return

    # Sort by entropy_score (ascending)
    scored_chunks.sort(key=lambda c: c["entropy_score"])

    n = min(args.samples, len(scored_chunks))
    low = scored_chunks[:n]
    high = scored_chunks[-n:]

    samples = {
        "high_entropy_examples": [],
        "low_entropy_examples": [],
        "transition_examples": []  # Reserved for future use
    }

    for i, ch in enumerate(high, start=1):
        samples["high_entropy_examples"].append({
            "id": f"he_{i:02d}",
            "source_file": ch["source_file"],
            "text": ch["text"],
            "metrics": ch["metrics"],
        })

    for i, ch in enumerate(low, start=1):
        samples["low_entropy_examples"].append({
            "id": f"le_{i:02d}",
            "source_file": ch["source_file"],
            "text": ch["text"],
            "metrics": ch["metrics"],
        })

    out_path = out_dir / "pattern_samples.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(samples, f, indent=2, ensure_ascii=False)

    print(f"Saved pattern_samples.json in {out_dir}")


def ask(prompt: str) -> str:
    print()
    print_wrapped(prompt)
    return input("> ").strip()


def cmd_reflect(args):
    """
    Stage 2: user reflection.

    Loads pattern_samples.json and walks through each example, asking optional
    questions about whether the user associates any internal feel with that
    type of text and, if so, how they would describe it.
    """
    profile_dir = Path(args.profile).expanduser().resolve()
    samples_path = profile_dir / "pattern_samples.json"
    out_path = profile_dir / "introspective_notes.json"

    if not samples_path.exists():
        print("pattern_samples.json not found. Run `init` first.")
        return

    samples = json.loads(samples_path.read_text(encoding="utf-8"))
    notes = {}

    print_wrapped(
        "Cognitive Crowbar does NOT analyze, diagnose, or classify you. "
        "It simply records any descriptions you choose to provide about how "
        "certain kinds of text patterns feel from the inside. You can always "
        "answer 'skip' or 'unsure', and you can close this program at any time."
    )
    input("\nPress Enter to continue...")

    for bucket_name in ["high_entropy_examples", "low_entropy_examples"]:
        for ex in samples.get(bucket_name, []):
            ex_id = ex["id"]
            print("\n" + "=" * 80)
            print(f"[{bucket_name} - {ex_id}] from {ex['source_file']}")
            print("-" * 80)
            print_wrapped(ex["text"])
            print("-" * 80)

            felt = ask(
                "When you are in a state where your text looks like this, "
                "do you notice ANY internal sensation or 'feel' at all? "
                "You can answer: yes / no / unsure / skip."
            ).lower()

            if felt == "skip":
                continue

            desc = ""
            if felt == "yes":
                desc = ask(
                    "In your own words, how would you describe that inner feel? "
                    "You can use images, textures, sounds, metaphors, or plain language. "
                    "Or you can type 'skip' to leave this blank."
                )
                if desc.lower() == "skip":
                    desc = ""

            valence = ask(
                "Does this kind of state usually HELP you, HINDER you, or feel NEUTRAL? "
                "(help / hinder / neutral / skip)"
            ).lower()

            if valence not in {"help", "hinder", "neutral"}:
                if valence != "skip":
                    # Treat unknown input as 'skip' rather than failing
                    valence = "skip"

            notes[ex_id] = {
                "bucket": bucket_name,
                "felt_anything": felt,
                "description": desc,
                "valence": valence,
            }

    with out_path.open("w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)

    print(f"\nSaved introspective_notes.json in {profile_dir}")


def cmd_summarize(args):
    """
    Stage 3: basic summary.

    Reads introspective_notes.json, extracts common descriptive terms, and
    writes mechanisms.json and a small README.md summarizing the user's own
    wording. No extra interpretation is added.
    """
    profile_dir = Path(args.profile).expanduser().resolve()
    notes_path = profile_dir / "introspective_notes.json"

    if not notes_path.exists():
        print("introspective_notes.json not found. Run `reflect` first.")
        return

    notes = json.loads(notes_path.read_text(encoding="utf-8"))

    words = []
    for n in notes.values():
        desc = n.get("description", "")
        for w in desc.split():
            w = w.strip(".,!?:;\"'()[]").lower()
            if len(w) >= 4:
                words.append(w)

    common_terms = [w for w, _ in Counter(words).most_common(10)]

    mech = {
        "common_terms": common_terms,
        "notes_summary": (
            "These terms are drawn from the user's own descriptions of how "
            "different text patterns feel. They are not an analysis or "
            "classification, just a compact summary of repeated wording."
        ),
    }

    mech_path = profile_dir / "mechanisms.json"
    with mech_path.open("w", encoding="utf-8") as f:
        json.dump(mech, f, indent=2, ensure_ascii=False)

    # Also create a simple human-readable summary file
    readme_lines = []
    readme_lines.append("# Cognitive Crowbar Profile (v0.1)")
    readme_lines.append("")
    readme_lines.append("## Common descriptive terms you used")
    readme_lines.append("")
    if common_terms:
        for w in common_terms:
            readme_lines.append(f"- {w}")
    else:
        readme_lines.append("- (no common terms detected; descriptions may be sparse)")
    readme_lines.append("")
    readme_lines.append(
        "> This file is generated from your own words. "
        "It is not an analysis or diagnosis."
    )
    (profile_dir / "README.md").write_text(
        "\n".join(readme_lines), encoding="utf-8"
    )

    print(f"Saved mechanisms.json and README.md in {profile_dir}")


# ---------------- Main ---------------- #

def main():
    parser = argparse.ArgumentParser(
        description=(
            "Cognitive Crowbar v0.1 — local, mechanism-based reflection tool "
            "for exploring patterns in text."
        )
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Extract simple pattern samples from text.")
    p_init.add_argument(
        "--input",
        required=True,
        help="Input directory containing .txt/.md files."
    )
    p_init.add_argument(
        "--out",
        required=True,
        help="Output profile directory (will be created if missing)."
    )
    p_init.add_argument(
        "--samples",
        type=int,
        default=5,
        help="Number of high/low examples to collect (default: 5)."
    )
    p_init.set_defaults(func=cmd_init)

    p_reflect = sub.add_parser(
        "reflect",
        help="Guided reflection on pattern samples."
    )
    p_reflect.add_argument(
        "--profile",
        required=True,
        help="Profile directory containing pattern_samples.json."
    )
    p_reflect.set_defaults(func=cmd_reflect)

    p_sum = sub.add_parser(
        "summarize",
        help="Summarize your descriptions into simple mechanisms."
    )
    p_sum.add_argument(
        "--profile",
        required=True,
        help="Profile directory containing introspective_notes.json."
    )
    p_sum.set_defaults(func=cmd_summarize)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
