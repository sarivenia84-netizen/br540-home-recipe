"""make.fun competition entry: BR540-inspired DIY perfume recipe.

Defines ENTRY as the exact competition submission text and provides
write_entry()/main() to produce the verified entry.txt output.
"""

# The exact submission line for the make.fun competition.
# Must be kept in sync with the competition specification verbatim.
# Contains only the six numbered lines 1-6, without sentinel markers.
ENTRY = """1. Materials (10 ml bottle, ~20 drops per ml): fir balsam absolute, oakmoss absolute, jasmine absolute, saffron infusion, ambergris tincture (Eden Botanicals); cedarwood Texas oil, ambroxan 5% in DPG, amberwood accord, sugar-cane accord (Perfumer's Apprentice); 96% perfumer's alcohol (Amazon).
2. Proportions (drops): base: fir balsam 12, cedarwood 10, ambroxan 24, oakmoss 6, sugar cane 4. Heart: amberwood 14, ambergris 8. Top: saffron 3, jasmine 2.
3. Order: weigh base oils into vial first, swirl 30 s; add heart, swirl; add top notes last, swirl gently 1 min - never shake the absolutes.
4. Dilution: top to 10 ml with 96% perfumer's alcohol for ~20% EDP; cap and swirl.
5. Maceration: upright, cool, dark, 21 days; shake daily the first week, then weekly. Amberwood sharpness rounds out by week 3.
6. Wear: patch test 24 h first; 1-2 dabs on pulse points (wrists, neck). Settled when the saffron-leather bite softens into a warm amber-woody glow. Keeps 12 months cool and dark.
"""


def write_entry(output_dir="/output"):
    """Write the ENTRY constant to entry.txt and self-verify the output.

    Args:
        output_dir: directory to write entry.txt into. Defaults to "/output".
                  The MAKEFUN_OUTPUT_DIR environment variable overrides this.

    Returns:
        The absolute path to the written entry.txt file.

    Raises:
        ValueError: if the written content does not match ENTRY + newline.
        OSError: if the directory cannot be created or the file cannot be written.
    """
    import os

    # Allow environment variable to override the default output directory
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir is not None:
        output_dir = env_dir

    # Create the output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Write ENTRY + newline to the file
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read the file back for verification
    with open(entry_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Self-check: written content must exactly match ENTRY + newline
    expected = ENTRY + "\n"
    if content != expected:
        raise ValueError(
            f"Written content mismatch!\n"
            f"Expected length: {len(expected)} chars\n"
            f"Got length: {len(content)} chars\n"
            f"Expected: {repr(expected[:80])}...\n"
            f"Got: {repr(content[:80])}..."
        )

    return entry_path


def main():
    """Entry point: parse arguments and write the competition entry.

    Supports --output-dir override and MAKEFUN_OUTPUT_DIR environment variable.
    Prints the path to the written entry.txt file.
    """
    import argparse
    import os

    parser = argparse.ArgumentParser(
        description="Write make.fun competition entry file."
    )
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR env var; default: /output)",
    )
    args = parser.parse_args()

    written_path = write_entry(args.output_dir)
    print(f"Entry written to: {written_path}")


if __name__ == "__main__":
    main()