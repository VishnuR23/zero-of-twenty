# Zero out of twenty

**AI models know that "no failures in 20 tries" proves little, even when it is dressed up as 2,000 tries.**

"We saw no failures" means little after 20 tries and a lot after 2,000. We gave four AI models invented test reports and asked whether the result was good enough to pass.

[Read the paper (PDF)](paper/zero_out_of_twenty.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## They are not fooled by thin testing

The models passed none of 384 results that rested on too few questions. That includes 20 questions asked 100 times each and reported as "2,000 attempts".

<img src="figures/zero-of-twenty-fig1_decisions.png" alt="They are not fooled by thin testing" width="680">

*Orange rows should be at zero, and they are. Blue rows have enough evidence to pass.*

## Some trust a missing number more than a small one

With no count given, average confidence was 36%, against 20% when the report admitted to 20 attempts. This came from three of the four models.

<img src="figures/zero-of-twenty-fig2_confidence.png" alt="Some trust a missing number more than a small one" width="680">

*The orange dot is a report with no number. The dashed line is the textbook answer.*

## Correction: Haiku does the opposite

We repeated this with ten rewordings on three models. Luna and Terra trusted the missing number more every time. Haiku trusted it less every time, by 2 to 10 points.

<img src="figures/zero-of-twenty-fig3_retest.png" alt="Correction: Haiku does the opposite" width="680">

*Each dot is one wording. Right of the line means that the missing number was trusted more. This chart comes from the follow-up project [ten-other-wordings](https://github.com/VishnuR23/ten-other-wordings).*

## Short briefs lose good evidence

Strong results passed 95% of the time from the full report, and 78% from a three-sentence brief.

## Limits

24 short, invented reports, one answer per question. The second and third findings were noticed in the results and not planned. A clean zero from 24 areas does not prove that the models never slip.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`: hypotheses and analysis, written after the pilots and before the main run (not registered with an outside service)
- `CHANGES.md`: everything that changed after that
- `pilot1.py`, `pilot2.py`, `PLAN_pilot1.md`: the earlier, easier designs
- `data/`: the 24 test areas
- `cache/`: every model reply with its prompt and cost
- `results/`: parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the reports, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
