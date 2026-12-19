import re, os
IDEA = open("idea.txt").read() if os.path.exists("idea.txt") else ""
from planner import ask

RULES = "Output the FULL HTML page only, ending with </html>. No JavaScript, no images, no invented facts, no testimonials, no forms, no icons or shapes."

def problems(h):
    p = []
    if "<iframe" in h: p.append("remove iframe")
    if 'href="#"' in h: p.append("remove links with href=#, or make them plain text")
    if [e for e in re.findall(r"[\w.]+@[\w.]+\.\w+", h) if e not in IDEA]: p.append("remove invented email address")
    m = re.search(r".*(sample|lorem|placeholder|showcase).*", h, re.I)
    if m: p.append("delete this whole line and its section, it is not from the idea: " + m.group(0).strip()[:200])
    if "2024" in h or "2025" in h: p.append("copyright year must be 2026")
    if re.search(r"gallery|meme|artwork|<img|(art|image|meme|photo|link) ?[0-9]|group link|coming soon|click here", h, re.I): p.append("remove gallery, memes, artwork, img and placeholder labels like Art 1 or Link 1, including their CSS and nav links; keep only real content from the idea")
    if re.search(r"YOUR_|pip install|pkg install|npm install|<button|demo.html|agentry --", h, re.I): p.append("remove invented install or run commands, placeholder text like YOUR_KEY, buttons that do nothing and links to pages that do not exist; the idea gave none")
    if re.search(r"testimonial|<blockquote|voices|project (one|two|three)", h, re.I): p.append("remove testimonials and fake project cards")
    if re.search(r"<form|<svg", h, re.I): p.append("remove forms, svg icons and decorative shapes")
    if "<button" in h.lower(): p.append("remove buttons that do nothing, use plain text")
    if not h.lower().rstrip().endswith("</html>"): p.append("page is cut off")
    return p

h = open("site.html").read()
for i in range(3):
    p = problems(h)
    print("round", i + 1, p)
    if not p: break
    h = ask("Fix these problems. " + RULES, "\n".join(p) + "\n\nHTML:\n" + h).replace("```html", "").replace("```", "").strip()
open("site.html", "w").write(h)
print("left:", problems(h))
