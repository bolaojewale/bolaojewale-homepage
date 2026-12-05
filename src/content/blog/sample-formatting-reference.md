---
title: "Sample: formatting reference"
description: "A draft that shows how headings, lists, code, quotes, and tables render. Delete it once real posts exist."
pubDate: 2026-12-04
tags: ["sample"]
draft: true
---

This is a draft sample post. It only appears in `pnpm dev` and on the dev
preview, never on the live site.

## Headings and text

Regular paragraphs use the site's body font. You can write **bold**, *italic*,
`inline code`, and [links](https://bolaojewale.com/).

### Lists

- First item
- Second item
- Third item

1. Step one
2. Step two

## Code

```bash
grep -i "failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c
```

```python
def is_suspicious(count: int, threshold: int = 5) -> bool:
    return count >= threshold
```

## Quotes and tables

> A quote stands out with a green bar on the left.

| Column | Meaning |
| ------ | ------- |
| One    | First   |
| Two    | Second  |
