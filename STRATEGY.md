# Strategy

Scoring is least CPU time among entries passing every hidden test, net of
a do-nothing control, so both the decode and what the program loads count.
Importing `re` alone costs more than decoding a long line, so this entry
imports only `os`.

Method (the fastest of the approaches the kit's timings describe, then
tuned further):

1. `bytes.translate` turns every letter into a space, leaving the counts
   whitespace-separated; `split()` + `map(int, ...)` parses them in C.
2. A second `translate` deletes digits and the newline, leaving the
   letters in order.
3. Zipping the streams and expanding each pair: counts under 65 (the
   overwhelming majority in every hidden-test shape) hit a precomputed
   table of 26 x 65 byte strings; larger counts use a plain multiply.
   Locally this beat the plain multiply version by roughly a quarter on
   the practice and full-size examples, and beat a byte-loop decoder and
   a str-based version by more.

File handling is minimal: list the input directory, read the one file,
write the decoded bytes plus a single LF. Verified byte-exact against all
six public examples (brief examples, k1000000, the 19-pair edge line,
72,000-pair practice, 100,000-pair / 1,000,000-letter full size).
