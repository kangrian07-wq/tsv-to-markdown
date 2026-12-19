# tsv-to-markdown

Copy cells in Excel or Google Sheets, paste, get a clean Markdown table.
Pipes are escaped, ragged rows padded, numeric columns right-aligned.
Zero dependencies, Python 3.9+.

## Try it in 1 minute

```bash
python3 tsv_to_markdown.py examples/prices.tsv
```

```markdown
| Item | Qty | Price |
| :--- | ---: | ---: |
| Apples | 12 | 1500 |
| Pears | 3 | 2000 |
```

Or straight from your clipboard paste:

```bash
python3 tsv_to_markdown.py < paste.txt
python3 tsv_to_markdown.py data.csv --csv
python3 tsv_to_markdown.py data.tsv --align left
```

The first row becomes the header. Cell line breaks become `<br>` so the
table never breaks.

## Tests

```bash
python3 -m unittest -v
```

MIT licensed.
