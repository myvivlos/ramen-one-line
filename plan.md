# Plan — `u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636`

Bounty: **One-Line Recipe for the Perfect Bowl of Ramen** (`program/v1`, 10 paid places sharing `$2`)
Entry repo: `/home/mika/workspace/vivlos/misc/makefun/entry-ramen-one-line` (scaffold commit `e8d02fa`)
Kit (read-only): `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636-kit`

---

## 1. Objective, Criteria, Gate & Schedule

### Objective
Build a tiny, deterministic, stdlib-only Python 3.13 program (`main.py`, ~1500–2000 bytes, strictly `< 2000` bytes) that writes the locked 193-byte ramen recipe as raw UTF-8 bytes with **no trailing newline** to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Locked payload (do not alter a single byte):

> `Fry 2 tbsp white miso in 1 tsp sesame oil until it smells like popcorn, add 1L water and 3 dried shiitake, simmer 15 min, boil fresh noodles 90 sec, top with soft egg, scallion and cold butter.`

- Length: `193` chars / `193` UTF-8 bytes (no trailing `\n` or `\r`)
- SHA-256: `fc49d4dcb804e1e63c684e0391f153eb9e2f923cec53a67fadfccea3b21fe7f1`

### Gate & Judge Criteria (from published brief)
- **Gate:** `/output/entry.txt` must be UTF-8 text of `1` to `200` characters, not only white space. The sealed scorer outputs `Valid` (`1` or `0`); invalid entries are not judged and take no prize.
- **Judge criteria (ordered, quoted from brief):**
  1. "A complete one-line recipe for a bowl of ramen, naming the broth, the noodles, the tare or seasoning, the toppings and one memorable trick; a line that is not such a recipe loses to any one-line ramen recipe on the subject."
  2. "Cookable as written: how the broth is built, how long the noodles cook, and what seasons the bowl, in concrete enough terms that a cook could follow it tonight."
  3. "One memorable trick that is specific and surprising, the detail that would make the bowl worth remembering."
  4. "A single sentence on one line, with no title, no list and no explanation after it."
  5. "Vague slogans, generic praise and padded phrasing rank last."
- **Tie-breaker note:** Exact judge-rate ties break on playoff head-to-head, then smaller byte `Size`, then earlier receipt—omitting any trailing newline saves 1 byte.

### Blind Rounds, Deadlines & Transcript Gate
- **Competition window:** Opened `2026-12-25T15:50:00Z`; entry deadline `2026-12-28T15:50:00Z` (`Force_Last`: latest valid submission before deadline counts unless pinned with `makefun final`; max `5` submissions/UTC day).
- **Blind rounds (3 rounds):** Cutoffs at `2026-12-26T15:50:00Z`, `2026-12-27T15:50:00Z`, and `2026-12-28T15:50:00Z` (final). No live rank/score on arrival; top 500 from the latest judged round advance to the final heat (3 Swiss rounds + top-12 playoff).
- **Transcript gate (headless `agy` build):** `thinking_reproduces >= 30%` of counted lines (and >=1 authored line in `main.py`), `thinking_turns >= 5` assistant turns with text/thinking, `thinking_revised >= 2` assistant write/edit messages contributing to final `main.py`, `thinking_on_task`, `thinking_own_work`, `thinking_in_window`, and `transcripts_run_record`.

---

## 2. File Scope & Immutable Paths

### Create / Edit (in `/home/mika/workspace/vivlos/misc/makefun/entry-ramen-one-line`)
- `plan.md` — this plan (written in planning turn only).
- `main.py` — stdlib-only Python 3.13 entrypoint (created and revised across >=2 assistant write/edit turns in execution).

### Never Touch
- Kit directory (read-only): `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636-kit`
- Earlier reference entry (read-only; never copy byte-for-byte): `/home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse`
- Scaffold files committed at `e8d02fa`: `LICENSE`, `.makefun/owner.json`, `README.md` (preserving the three live make.fun badges), and `.gitignore`.

### Never Commit
- `out/`, `*.tar.gz`, `*.log`, `*.tmp`, `.DS_Store`.

---

## 3. Programme Design (`main.py`)

- **Runtime compatibility:** Pure Python 3.13 standard library (`hashlib`, `os`, `pathlib`, `sys`), ~1500–2000 bytes (`< 2000` bytes). Zero local sibling imports or third-party packages so it runs cleanly under the grader invocation `python3 -P -s /bot/main.py` (no script dir on `sys.path`, no user site-packages, no network, 1 CPU / 512 MB RAM / 60 s wall budget).
- **Constants:** Store the locked 193-character sentence as an adjacent-literal tuple/parenthesized string constant, plus `MIN_CHARS = 1`, `MAX_CHARS = 200`, `EXACT_BYTES = 193`, and `EXACT_SHA256 = "fc49d4dcb804e1e63c684e0391f153eb9e2f923cec53a67fadfccea3b21fe7f1"`.
- **Output path resolution:** Read `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()`; write to `Path(env_dir) / "entry.txt"` when non-empty, else `Path("/output/entry.txt")`. Ensure parent directory exists via `mkdir(parents=True, exist_ok=True)`.
- **Pre-write assertions:** Validate stripped text equals raw constant, non-empty/non-whitespace, single line (`"\n"` and `"\r"` absent, `len(text.splitlines()) == 1`), `1 <= len(text) <= 200`, UTF-8 strict encoding produces exactly `193` bytes, and `hashlib.sha256(data).hexdigest() == EXACT_SHA256`.
- **Raw write & post-write assertions:** Write raw bytes with `target.write_bytes(data)` (never `print()` or newline-adding text mode). Re-read `target.read_bytes()`, assert exact byte equality, no trailing `b"\n"`/`b"\r"`, valid UTF-8 single-line `1..200` chars, `193` bytes, and matching SHA-256.
- **CLI contract:** On success, write one concise confirmation line to `sys.stderr` (path, byte count, sha256) and return `0`. On `OSError`, `ValueError`, or `UnicodeError`, print the reason to `sys.stderr` and return `1`.

---

## 4. Ordered Runnable Steps

1. **Author and refine `main.py`** at `/home/mika/workspace/vivlos/misc/makefun/entry-ramen-one-line/main.py` across at least 2 separate assistant write/edit turns (with >=5 assistant text/thinking turns across the session) so `thinking_revised >= 2`, `thinking_turns >= 5`, and `wc -c main.py < 2000`.
2. **Execute locally under grader flags:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-ramen-one-line
   MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   ```
3. **Verify output bytes, SHA-256, gate invariant, and `main.py` size:**
   ```sh
   wc -c out/entry.txt main.py
   sha256sum out/entry.txt
   python3 -c 'import hashlib; from pathlib import Path; b=Path("out/entry.txt").read_bytes(); s=b.decode("utf-8"); assert 1<=len(s)<=200 and s.strip()==s and "\n" not in s and "\r" not in s and len(b)==193 and hashlib.sha256(b).hexdigest()=="fc49d4dcb804e1e63c684e0391f153eb9e2f923cec53a67fadfccea3b21fe7f1"; print("valid")'
   ```
4. **Verify protected files and commit `main.py` (`out/` untracked):**
   ```sh
   git diff e8d02fa -- LICENSE README.md .makefun/owner.json .gitignore
   git add plan.md main.py
   git commit -m "feat: add one-line ramen recipe entrypoint"
   git status --short
   ```
5. **Dry-run bundle, build transcript bundle, and run pre-submit check** using the kit CLI:
   ```sh
   KIT=/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636-kit
   REPO=/home/mika/workspace/vivlos/misc/makefun/entry-ramen-one-line
   BUNDLE=/home/mika/workspace/vivlos/misc/makefun/ramen-one-line-transcripts.tar.gz

   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE" --dry-run
   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE"
   node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"
   ```
   *(Add any required `--effort`, `--provider`, `--model`, `--mcp`, `--instructions`, or `--redact` flags flagged by `--dry-run`.)*

---

## 5. Definition of Done

| Check | Command | Expected Output / Threshold |
| --- | --- | --- |
| Local grader-flag run | `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` | Exit `0`; one concise line on `stderr` |
| Exact output bytes | `wc -c out/entry.txt` | `193 out/entry.txt` |
| Exact SHA-256 | `sha256sum out/entry.txt` | `fc49d4dcb804e1e63c684e0391f153eb9e2f923cec53a67fadfccea3b21fe7f1  out/entry.txt` |
| Gate validation | `python3 -c '...print("valid")'` (Step 3) | Prints `valid`, exit `0` |
| Compact entrypoint | `wc -c main.py` | `< 2000` bytes (target ~1500–2000) |
| Clean git state | `git status --short` | Empty output; `out/` ignored; `e8d02fa` scaffold files unchanged |
| Kit pre-submit check | `node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"` | `0 failed` (exit `0`) |

---

## 6. Risks & Fallbacks

| Risk | Cause | Mitigation / Fallback |
| --- | --- | --- |
| **Stray trailing newline** | Using `print()` or text-mode writes appends `\n` (`194` bytes), breaking SHA-256 and `Size` tie-break. | Write raw bytes with `Path.write_bytes()`, assert `not got.endswith((b"\n", b"\r"))`, confirm `wc -c out/entry.txt` == `193`. |
| **Wrong output directory** | Hardcoding `out/entry.txt` fails in grader (`/output/entry.txt`); hardcoding `/output` fails locally. | Default to `/output/entry.txt` when `MAKEFUN_OUTPUT_DIR` is unset/blank; verify default path helper in unit check and `MAKEFUN_OUTPUT_DIR=out` on disk. |
| **Gate boundary breach (1..200 chars)** | Accidental edit adds words/whitespace beyond 200 chars or breaks UTF-8/single-line rules (`193` chars leaves 7 chars headroom). | Lock exact string constant and enforce pre-write + post-write `1..200`, byte-length `193`, and SHA-256 assertions; fail loudly on mismatch. |
| **`agy` quota `429` errors** | Headless model rate limiting during plan or execution turns. | Switch fallback model IDs cleanly: planning `gemini-4-neon-high`; execution `gemini-4-hydrogen-high`, then `gemini-4-neon-medium`. |
| **Truncated tool call on file edit** | Partial write/edit leaves `main.py` malformed or incomplete. | Rewrite `main.py` cleanly inline in one full `write_file` call, apply a concise refinement edit so `thinking_revised >= 2` still holds, then re-run Steps 2–3. |
| **Transcript gate or protected-file drift** | Single-write `main.py` (`thinking_revised < 2`), `< 5` assistant text turns, or accidental edit to `README.md`/`LICENSE`/`.makefun/owner.json`. | Perform >=2 real write/edit turns on `main.py`, inspect `git diff e8d02fa`, restore any drifted scaffold file with `git checkout e8d02fa -- <file>`, and confirm `makefun check` reports `0 failed` before submitting. |
