# grok-cli

A minimal command-line client for the xAI Grok API. **Zero dependencies** — only Python 3.10+ and the standard library.

## Why

Sometimes you want Grok in a shell pipe, a cron job, or a script — without installing an SDK or writing a wrapper. This is ~70 lines, one file, no `pip install`.

## Install

```sh
git clone https://github.com/<you>/grok-cli
export XAI_API_KEY="xai-..."
```

## Usage

```sh
# one-shot
python3 grok.py "explain what a monad is, in two sentences"

# pipe a file in
cat notes.txt | python3 grok.py -s "Summarize in 3 bullets"

# pick a model / temperature
python3 grok.py -m grok-4-latest -t 0.2 "rewrite this paragraph formally"

# raw JSON (for scripts)
python3 grok.py --json "list 3 uses of regex"
```

## Flags

| Flag | Default | Meaning |
|---|---|---|
| `-m, --model` | `grok-4-latest` | model id |
| `-s, --system` | none | system prompt |
| `-t, --temperature` | `0.7` | sampling temperature |
| `--json` | off | print JSON instead of raw text |

## Notes

- Reads `XAI_API_KEY` from the environment; never logs it.
- 120 s timeout per request.
- Exit code 1 on missing key.

## Roadmap

- [ ] streaming (`stream: true`)
- [ ] `--model-list`
- [ ] config file (`~/.grokcli`)
- [ ] shell completion

## License

MIT
