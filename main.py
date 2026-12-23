import os

# Fastest run-length decoder.
#
# The whole line is split into its two streams with bytes.translate, which
# runs in C: turning every letter into a space leaves the counts separated
# by whitespace for split() + map(int), and deleting every digit and the
# newline leaves just the letters, in order.  Zip the two streams back
# together and expand each pair.  Most counts are small, so expansions for
# counts under 65 are precomputed once at import (26 letters x 65 lengths
# is tiny); larger counts fall back to a plain bytes multiply.  No re
# module is loaded -- importing it costs more CPU than the decode itself
# on the long tests.

_LETTERS_TO_SPACES = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b" " * 26
)
_DIGITS_AND_LF = b"0123456789\n"
_SINGLE = [bytes([c]) for c in range(97, 123)]
_EXPANDED = [[bytes([c]) * n for n in range(65)] for c in range(97, 123)]


def decode(data):
    counts = map(int, data.translate(_LETTERS_TO_SPACES).split())
    letters = data.translate(None, _DIGITS_AND_LF)
    parts = [
        _EXPANDED[c - 97][n] if n < 65 else _SINGLE[c - 97] * n
        for c, n in zip(letters, counts)
    ]
    parts.append(b"\n")
    return b"".join(parts)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as f:
        f.write(decode(data))


main()
