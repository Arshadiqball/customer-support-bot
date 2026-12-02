# Customer Support Chatbot

A customer support bot that answers from an FAQ and says when it does not know.

People look this up as `customer support chatbot github` when they want source code they can run, read, and change.

## Features

- Articles have an id and a body.
- Two shared words are required for a hit.
- A miss returns the handoff sentence.
- Duplicate article ids are rejected.

## Quick start

```bash
python customer_support_bot.py
python test_customer_support_bot.py
```

## Example

```python
from customer_support_bot import Desk
d = Desk()
d.add("a1", "Refunds take five business days.")
print(d.answer("How many days do refunds take?")["source"])
```

## How it fits together

Load the help center articles, then answer(). The handoff sentence is what you show before a human takes over.

## Limits

It will not answer from general knowledge.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
