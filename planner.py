import os, requests, time

def ask(system, user):
    for _ in range(3):
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]},
            json={"model": "openai/gpt-oss-120b",
                  "messages": [{"role": "system", "content": system},
                               {"role": "user", "content": user}]},
        ).json()
        if "choices" in r:
            return r["choices"][0]["message"]["content"]
        print(r.get("error", r))
        time.sleep(25)
    raise SystemExit("gave up")

PLANNER = ("You are a planner. Turn the idea into a spec for a single-page "
           "website: title, sections, features, colors. Static page only: "
           "no logins, no backend, no chat. Do not invent teams, projects, apps or features that the idea does not state. Max 150 words, bullets.")

if __name__ == "__main__":
    print(ask(PLANNER, input("Your idea: ")))
