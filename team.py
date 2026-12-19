from planner import ask, PLANNER

RULES = ("ONE self-contained HTML file, inline CSS, mobile friendly, no JavaScript, "
         "no images, dark text on light background. Do not invent people, quotes, "
         "emails, apps or facts; use only what the idea says. Write ONLY facts that appear in the idea: no degree branch, years, hobbies, interests, skills or personal descriptions unless the idea says them. NO testimonials or quotes, NO forms, NO social icons, NO decorative shapes, NO project or app cards unless the idea lists them. Under 120 lines. Output only code.")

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
issues = ask("You are a strict reviewer. The idea was: " + idea + ". List max 5 problems: typos, placeholder text, anything on the page that the idea does not state (invented teams, projects, features, claims), buttons or links that go nowhere. Bullets only.", html)
print(issues)
fixed = build("Fix every listed problem and output the FULL page. " + RULES, "PROBLEMS:\n" + issues + "\n\nHTML:\n" + html)
open("site.html", "w").write(fixed)
print("saved site.html", len(fixed))
import runner
