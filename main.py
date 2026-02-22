from bs4 import BeautifulSoup
import re

INPUT_FILE = "input.html"
OUTPUT_FILE = "output.cleaned.html"

# -------------------- Regex --------------------
ARABIC_RE = re.compile(r'^[\u0600-\u06FF\s:،]+$')
TOC_ENTRY_RE = re.compile(r'^\d+\s*(.*?)(?:\.{2,}|$)')  # match numbers + text before dots

# -------------------- Text Normalization --------------------
def normalize_arabic_text(text):
    # Remove tatweel (kashida) ـــــ
    text = re.sub(r'ـ+', '', text)
    # Normalize whitespace
    text = " ".join(text.split())
    return text.strip()

# -------------------- HTML Cleaning --------------------
def clean_html(html):
    soup = BeautifulSoup(html, "lxml")

    # Remove all class & style attributes
    for tag in soup.find_all(True):
        tag.attrs.pop("class", None)
        tag.attrs.pop("style", None)

    return soup

def flatten_paragraphs(soup):
    for p in soup.find_all("p"):
        inner_p = p.find("p")
        if inner_p:
            p.replace_with(inner_p)
    return soup

def remove_empty_spans(soup):
    for span in soup.find_all("span"):
        if not span.get_text(strip=True):
            span.decompose()
        elif not span.attrs:
            span.unwrap()
    return soup

def remove_empty_paragraphs(soup):
    for p in soup.find_all("p"):
        if not p.get_text(strip=True):
            p.decompose()
    return soup

def normalize_whitespace(soup):
    for tag in soup.find_all(text=True):
        if tag.parent.name not in ["script", "style"]:
            cleaned = normalize_arabic_text(tag)
            tag.replace_with(cleaned)
    return soup

def normalize_blocks(soup):
    for tag in soup.find_all(["div", "span"]):
        if tag.get_text(strip=True):
            tag.name = "p"
    return soup

# -------------------- Heading Detection --------------------
def is_heading(text):
    if not text:
        return False
    text = normalize_arabic_text(text)
    # Arabic-only titles (allow : and ،)
    if ARABIC_RE.match(text.replace(":", "").replace("،", "")):
        if 6 <= len(text) <= 70:
            return True
    return False

# -------------------- Convert paragraphs to headings --------------------
def convert_headings(soup):
    for p in soup.find_all("p"):
        raw = p.get_text()
        text = normalize_arabic_text(raw)

        if is_heading(text):
            prev_tag = p.find_previous_sibling()
            if prev_tag and prev_tag.name and prev_tag.name.startswith("h"):
                h_tag = soup.new_tag("h3")
            else:
                h_tag = soup.new_tag("h2")

            h_tag.string = text
            if p.has_attr("dir"):
                h_tag["dir"] = p["dir"]
            p.replace_with(h_tag)
    return soup

# -------------------- Split by TOC --------------------
def split_by_toc(soup):
    # Find the TOC heading
    toc_h2 = soup.find(lambda t: t.name=="h2" and "الفهرست" in t.get_text())
    if not toc_h2:
        return soup  # no TOC found

    # Get all TOC entries
    toc_entries = []
    for p in toc_h2.find_next_siblings("p"):
        text = p.get_text()
        match = TOC_ENTRY_RE.match(text)
        if match:
            toc_entries.append(normalize_arabic_text(match.group(1)))

    # Find all real headings (without numbers/dots)
    real_headings = [h for h in soup.find_all("h2") if "الفهرست" not in h.get_text()]

    # Map TOC entries → real headings
    for toc_entry, heading in zip(toc_entries, real_headings):
        heading.string = toc_entry  # replace heading text with TOC text

    # Optional: remove TOC after processing
    toc_h2.decompose()
    for p in toc_h2.find_next_siblings("p"):
        p.decompose()

    return soup

# -------------------- Pipeline --------------------
def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    soup = clean_html(html)
    soup = flatten_paragraphs(soup)
    soup = remove_empty_spans(soup)
    soup = remove_empty_paragraphs(soup)
    soup = normalize_whitespace(soup)
    soup = convert_headings(soup)
    soup = normalize_blocks(soup)
    soup = split_by_toc(soup)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(soup.prettify())

    print("✅ HTML cleaned, structured, and split by TOC → output.cleaned.html")

if __name__ == "__main__":
    main()
