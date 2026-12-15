# rulal

rulal is a Python utility that inspects TOML files for key quote issues and returns a precise exit code.

rulal - key quote for TOML files, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/gomyx/rulal/releases)
- [Wiki](https://github.com/gomyx/rulal/wiki)

## Getting it

```sh
pip install git+https://github.com/gomyx/rulal
```

Single file, standard library only. Works on Python 3.10 or newer.

## Running it

```sh
python -m rulal sample.toml
```

From code:

```python
from main import run

code = run(["--write", "sample.toml"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Flags

| Option | Effect |
|---|---|
| `--write` | save a repaired copy as <input>.fixed |
| `-` | read from stdin |
| `--format ndjson` | one JSON object per finding |
| `--silent` | suppress output; rely on the exit code |
| `--limit N` | inspect at most N tables |

## Motivation

The short version: integers are 64-bit, so larger values must be strings. Also, local date-times carry no offset and are easy to misread as UTC.

## What it catches

- A table cannot be defined twice, even with the same keys.
- Dotted keys and table headers can define the same table in conflicting ways.
- Inline tables cannot span multiple lines in TOML 1.0.

## Questions

**Will it modify my TOML files?**
No. `--write` creates a separate file and leaves the original alone.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.


## Helping out

Bug reports with a tiny reproducing table get fixed first.

## Notes on TOML files

Integers are 64-bit, so larger values must be strings. Local date-times carry no offset and are easy to misread as UTC. A table cannot be defined twice, even with the same keys. Dotted keys and table headers can define the same table in conflicting ways. Inline tables cannot span multiple lines in TOML 1.0. Arrays of tables ([[x]]) and plain arrays look similar but behave differently.

## Sample output

```
rulal [pass] table #1: integers are 64-bit, so larger values must be strings
rulal [pass] table #2: local date-times carry no offset and are easy to misread as 
rulal [pass] table #3: a table cannot be defined twice, even with the same keys
rulal [note] table #4: dotted keys and table headers can define the same table in c
rulal [pass] table #5: inline tables cannot span multiple lines in TOML 1.0
rulal [repair] table #6: arrays of tables ([[x]]) and plain arrays look similar but b
rulal [note] table #7: integers are 64-bit, so larger values must be strings
rulal [note] table #8: local date-times carry no offset and are easy to misread as 
rulal [pass] table #9: a table cannot be defined twice, even with the same keys
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Ambiguity is reported, never guessed. Findings go to stdout, diagnostics to stderr. Strict by default, with flags to loosen.

## History

- v0.1.0: initial tagged release.
