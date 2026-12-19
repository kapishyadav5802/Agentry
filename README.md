# Agentry

A team of AI agents that turns a plain-words idea into a free one-page website, for people with an idea and no money.

Live demo: https://kapishyadav5802.github.io/Agentry/

## How it works
Planner, Coder, Reviewer, Fixer, then a code-based Runner that checks the page.
Run `python team.py` and type your idea.

Built with plain Python and the free Groq API, fully on a phone.
## Run it yourself
First put planner.py, team.py and runner.py in one folder.
1. Get a free API key at console.groq.com/keys
2. `export GROQ_API_KEY="your-key"` then `clear`
3. `python team.py`
4. Type your idea in plain words
5. Your page is saved as `site.html`

Never put your key in a file or a screenshot.
## How it keeps pages honest

- The Reviewer tries to list any line, command, URL or claim your idea did not say.
- `runner.py` runs code checks and sends problems back to the Fixer, up to 3 rounds. It blocks galleries, placeholder text like "Link 1", invented install commands and buttons. An email is allowed only if it is in your idea.
- It is not perfect. The AI can still miss things, so always check the page before you publish it.

## Free tier limits

- Groq's free tier allows about 8000 tokens per minute and about 100 requests per day. One run uses several requests, so a day of testing can hit the daily limit.

## License

MIT
