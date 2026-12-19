from planner import ask, PLANNER

RULES = ("ONE self-contained HTML file, inline CSS, mobile friendly, no JavaScript, "
         "no images, dark text on light background. Do not invent people, quotes, "
         "emails, apps or facts; use only what the idea says. Write ONLY facts that appear in the idea: no degree branch, years, hobbies, interests, skills or personal descriptions unless the idea says them. NO testimonials or quotes, NO forms, NO social icons, NO decorative shapes, NO project or app cards unless the idea lists them. Under 120 lines. Match the page size to the idea: a short idea gets only 2-3 short sections, fewer is better. NO text like Link 1, Group Link, Coming soon or Click here. NEVER write that fans share, join or submit anything. NO <img> tags, NO photo gallery, NO Instagram/Twitter/Facebook links unless the idea gives the exact account, NO section where fans submit or share anything. Text on solid backgrounds only, never over gradients or splits. Include <meta name=viewport content='width=device-width,initial-scale=1'> and CSS: *{box-sizing:border-box} h1,h2,p{overflow-wrap:anywhere} h1{font-size:clamp(1.6rem,8vw,3rem)}. No fixed pixel widths. Output only code.")

def build(system, user):
    for _ in range(3):
        h = ask(system, user).replace("```html", "").replace("```", "").strip()
        if h.lower().endswith("</html>"):
            return h
    raise SystemExit("failed 3 times")

idea = input("Your idea: ")
spec = ask(PLANNER, idea)
html = build("You are a coder. Build the spec as " + RULES, spec)
open("site.html", "w").write(html)
print("coded", len(html))
issues = ask("You are a strict reviewer. The idea was: " + idea + ". Check every sentence, command, URL, number, license, platform and feature on the page against the idea. FIRST list EVERY item the idea does not state (invented commands, install steps, licenses, platforms, features, claims), quoting the exact line. THEN list placeholder text, typos, and buttons or links that go nowhere. Ignore CSS, accessibility and style. Max 8 bullets, bullets only.", html)
print(issues)
fixed = build("Fix every listed problem and output the FULL page. " + RULES, "PROBLEMS:\n" + issues + "\n\nHTML:\n" + html)
open("site.html", "w").write(fixed)
print("saved site.html", len(fixed))
open("idea.txt", "w").write(idea)
import runner
