# Receipt Scanner

A receipt scanner for labeled text. Merchant, total, and tax must all be present.

People look this up as `receipt scanner github` when they want source code they can run, read, and change.

## Features

- Required fields are merchant, total, tax.
- Each field is a label and a value.
- Missing fields fail the parse.
- Blank values do not count.

## Quick start

```bash
python receipt_scanner.py
python test_receipt_scanner.py
```

## Example

```python
from receipt_scanner import parse
print(parse("""merchant: sample-merchant
total: sample-total
tax: sample-tax"""))
```

## How it fits together

Pass the text of the document, one labeled line at a time. parse() returns the fields.

## Limits

The labels are the words on the left of the colon. A scan still needs a text layer or OCR before this step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
