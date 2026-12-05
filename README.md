# x-post-reader

A tiny CLI to read X posts (text, media, quotes) via the FxTwitter public API.

Built for an AI-assisted crypto trading research workflow. Built with Grok assistance — developed and validated with Grok in daily use.

## Features

- Reads post text, images, videos, and quoted posts
- No API key needed
- Pure Python standard library + curl

## Usage

```bash
python3 xread.py <x-url>
```

## Example

```bash
python3 xread.py https://x.com/example/status/1234567890
```

Output style:

```text
作者: Example User (@example)
时间: <created_at>
正文: <post text>
photo: <image url>
video: <video url>
引用: @someone: <quoted post text>
```

## Requirements

- Python 3
- curl
