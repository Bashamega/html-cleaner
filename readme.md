
# Arabic HTML Cleaner & TOC Processor

A Python script to clean, normalize, and structure Arabic HTML content. It also detects headings and aligns them with a Table of Contents (TOC) if present. Ideal for preparing Arabic HTML documents for publishing, conversion, or further processing.

---

## Features

* **HTML Cleaning**

  * Removes all `class` and `style` attributes.
  * Flattens nested `<p>` tags.
  * Removes empty `<span>` and `<p>` tags.
  * Converts `<div>` and `<span>` blocks with text into `<p>` tags.

* **Text Normalization**

  * Removes Arabic tatweel (`ـ`) characters.
  * Normalizes whitespace.
  * Ensures consistent Arabic-only headings.

* **Heading Detection**

  * Detects headings based on Arabic text patterns and length.
  * Converts `<p>` paragraphs into `<h2>`/`<h3>` as appropriate.

* **TOC Processing**

  * Reads a Table of Contents (`الفهرست`) in the HTML.
  * Maps TOC entries to real headings in the content.
  * Optionally removes the TOC from the final document.

* **Pipeline**

  * Full automation from raw HTML → cleaned, structured HTML ready for publishing.

---

## Requirements

* Python 3.8+
* [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
* lxml parser

Install dependencies with:

```bash
pip install beautifulsoup4 lxml
```

---

## Usage

1. Place your input HTML file as `input.html` in the same directory.
2. Run the script:

```bash
python clean_arabic_html.py
```

3. The cleaned and structured output will be saved as `output.cleaned.html`.

---

## Configuration

* `INPUT_FILE` – Path to your raw HTML file.
* `OUTPUT_FILE` – Path to save the cleaned HTML file.
* `ARABIC_RE` – Regex for detecting Arabic-only headings.
* `TOC_ENTRY_RE` – Regex to extract entries from numbered Table of Contents.

---
Do you want me to 
