# Zero out of twenty

"We saw no failures" means little after 20 tries and a lot after 2,000. This project tests whether AI models that read safety reports know the difference.

**Paper:** [paper/zero_out_of_twenty.pdf](paper/zero_out_of_twenty.pdf)

![Main result](figures/zero-of-twenty-fig1_decisions.png)

- **Good news first.** Four models passed none of 384 results that rested on too few questions, even when 20 questions were asked 100 times each and reported as "2,000 attempts".
- **A missing number is trusted more than a small one.** With no count given, average confidence was 36%, against 20% when the report admitted to 20 attempts. This came from three of the four models. In a [later repeat](https://github.com/VishnuR23/ten-other-wordings) with ten rewordings, GPT-6 Luna and GPT-6.1 Terra did it every time, and Claude Haiku did the opposite every time, by 2 to 10 points.
- **Short briefs lose good evidence.** Strong results passed 95% of the time from the full report and 78% from a three-sentence brief.

Limits: 24 short, invented reports, one answer per question. The second and third findings were noticed in the results and not planned. A clean zero from 24 areas does not prove that the models never slip.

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
