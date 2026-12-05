
import os
import html

# Define alphabet patterns
patterns = {
    'A': ["  *  ", " * * ", "*****", "*   *", "*   *"],
    'B': ["**** ", "*   *", "**** ", "*   *", "**** "],
    'C': [" ****", "*    ", "*    ", "*    ", " ****"],
    'D': ["**** ", "*   *", "*   *", "*   *", "**** "],
    'E': ["*****", "*    ", "**** ", "*    ", "*****"],
    'F': ["*****", "*    ", "**** ", "*    ", "*    "],
    'G': [" ****", "*    ", "* ***", "*   *", " ****"],
    'H': ["*   *", "*   *", "*****", "*   *", "*   *"],
    'I': ["*****", "  *  ", "  *  ", "  *  ", "*****"],
    'J': ["*****", "   * ", "   * ", "*  * ", " **  "],
    'K': ["*   *", "*  * ", "***  ", "*  * ", "*   *"],
    'L': ["*    ", "*    ", "*    ", "*    ", "*****"],
    'M': ["*   *", "** **", "* * *", "*   *", "*   *"],
    'N': ["*   *", "**  *", "* * *", "*  **", "*   *"],
    'O': [" *** ", "*   *", "*   *", "*   *", " *** "],
    'P': ["**** ", "*   *", "**** ", "*    ", "*    "],
    'Q': [" *** ", "*   *", "*   *", " *** ", "    *"],
    'R': ["**** ", "*   *", "**** ", "*  * ", "*   *"],
    'S': [" ****", "*    ", " *** ", "    *", "**** "],
    'T': ["*****", "  *  ", "  *  ", "  *  ", "  *  "],
    'U': ["*   *", "*   *", "*   *", "*   *", " *** "],
    'V': ["*   *", "*   *", "*   *", " * * ", "  *  "],
    'W': ["*   *", "*   *", "* * *", "** **", "*   *"],
    'X': ["*   *", " * * ", "  *  ", " * * ", "*   *"],
    'Y': ["*   *", " * * ", "  *  ", "  *  ", "  *  "],
    'Z': ["*****", "   * ", "  *  ", " *   ", "*****"],
    ' ': ["     ", "     ", "     ", "     ", "     "]
}

# Read input from GitHub Actions
word = os.environ.get("WORD", "").strip().upper()

# Validate input
if not word:
    raise ValueError("Please provide a word.")

if len(word) > 20:
    raise ValueError("Maximum allowed length is 20 characters.")

if not all(char in patterns for char in word):
    raise ValueError("Only English alphabets and spaces are allowed.")

# Generate pattern
star_rows = []

for row in range(5):
    line = "  ".join(patterns[char][row] for char in word)
    star_rows.append(line)

pattern_output = "\n".join(star_rows)

safe_word = html.escape(word)
safe_pattern = html.escape(pattern_output)

# Continue with your existing HTML generation code here.
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StarCraft | Pattern Generator</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family: Inter, Arial, sans-serif;
    background: #0b1120;
    color: #e2e8f0;
    min-height: 100vh;
    padding: 40px 20px;
}}

.container {{
    max-width: 950px;
    margin: auto;
}}

header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 65px;
}}

.logo {{
    font-size: 22px;
    font-weight: 800;
    color: #60a5fa;
    letter-spacing: 2px;
}}

.tag {{
    color: #4ade80;
    background: #123329;
    padding: 8px 14px;
    border-radius: 30px;
    font-size: 12px;
}}

.hero {{
    text-align: center;
    margin-bottom: 40px;
}}

.hero h1 {{
    font-size: clamp(32px, 6vw, 52px);
    margin-bottom: 12px;
}}

.hero h1 span {{
    color: #60a5fa;
}}

.hero p {{
    color: #94a3b8;
    font-size: 16px;
}}

.card {{
    background: #172033;
    border: 1px solid #29364d;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 25px;
}}

.label {{
    color: #94a3b8;
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 12px;
}}

.word {{
    font-size: 30px;
    font-weight: 800;
    color: #60a5fa;
    letter-spacing: 5px;
    overflow-wrap: anywhere;
}}

.output {{
    background: #080e1a;
    border: 1px solid #29364d;
    border-radius: 12px;
    padding: 25px 15px;
    overflow-x: auto;
}}

pre {{
    width: max-content;
    min-width: 100%;
    text-align: center;
    color: #38bdf8;
    font-size: clamp(12px, 2vw, 20px);
    line-height: 1.8;
    font-weight: bold;
    margin: 0;
    font-family: Consolas, monospace;
}}

button {{
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 12px 20px;
    cursor: pointer;
    font-weight: 600;
    margin-top: 18px;
}}

button:hover {{
    background: #1d4ed8;
}}

footer {{
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 40px;
}}

@media(max-width: 600px) {{
    body {{
        padding: 25px 12px;
    }}
    .card {{
        padding: 20px 12px;
    }}
    header {{
        margin-bottom: 40px;
    }}
}}
</style>
</head>

<body>
<div class="container">

<header>
    <div class="logo">✦ STARCRAFT</div>
    <div class="tag">● GENERATED SUCCESSFULLY</div>
</header>

<section class="hero">
    <h1>Turn words into <span>art.</span></h1>
    <p>A little Python magic, one star at a time.</p>
</section>

<div class="card">
    <div class="label">YOUR WORD</div>
    <div class="word">{safe_word}</div>
</div>

<div class="card">
    <div class="label">YOUR CREATION</div>
    <div class="output">
        <pre id="pattern">{safe_pattern}</pre>
    </div>
    <button onclick="copyPattern()">Copy Pattern</button>
</div>

<footer>
    Built with Python ♥ GitHub Actions
    <br><br>
    Automated Star Pattern Generator
</footer>

</div>

<script>
function copyPattern() {{
    const text = document.getElementById("pattern").innerText;

    navigator.clipboard.writeText(text).then(() => {{
        const button = document.querySelector("button");
        button.innerText = "Copied!";
        setTimeout(() => button.innerText = "Copy Pattern", 2000);
    }});
}}
</script>

</body>
</html>
"""

# Save generated HTML
with open("index.html", "w", encoding="utf-8") as file:
    file.write(page)

print("HTML page generated successfully!")
print("Word:", word)
print("Output file: index.html")
