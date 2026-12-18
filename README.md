# What happens when a Linux command takes longer to respond?

**University of Maryland · ACES Honors College · HACS 200 · Group 1F**

Our team varied the response time of common commands in high-interaction Linux honeypots. We wanted to know whether small delays changed how long visitors stayed connected. We measured session duration and command activity across four final configurations.

**The result depends on how we count visits.** Across 6,560 non-timeout observations, average session duration was higher in each delayed configuration than in the baseline. The differences were small, and the evidence for a difference in means weakened when we restricted the analysis to unique IP addresses.

![Distribution of non-timeout session durations in seconds for the baseline and three delay conditions](session-distribution.png)

## What changed?

The table shows how many extra seconds a session lasted on average relative to the baseline. The intervals account for all six pairwise comparisons using Tukey's HSD.

| Command delay | Mean difference | Simultaneous 95% confidence interval |
|---|---:|---:|
| 1 second | +0.2635 s | +0.1130 to +0.4141 s |
| 2 seconds | +0.4499 s | +0.2802 to +0.6196 s |
| 5 seconds | +0.2203 s | +0.0301 to +0.4106 s |

The two-second configuration had the largest observed difference. None of the three comparisons **between delayed configurations** reached the 5% significance threshold, so the data do not establish an optimal delay.

## How robust was the result?

| One-way ANOVA | Observations | F statistic | Reported p-value | Variance explained |
|---|---:|---:|---:|---:|
| [All non-timeout sessions](session-anova.png) | 6,560 | 18.985 | 2.96 × 10⁻¹² | 0.861% |
| [Unique-IP analysis](unique-ip-anova.png) | 2,889 | 0.918 | 0.431 | 0.095% |

Repeated visits can give a small number of sources disproportionate influence. An IP address is also an imperfect proxy for a person. Both analyses measure elapsed time, which includes time spent waiting for a response. Longer sessions alone cannot establish greater engagement or deterrence.

The team encountered an unreliable ten-second condition during container recycling. The report describes pooling those observations with the control and separately excluding 2,276 records. That limits how cleanly we can interpret the baseline. A follow-up study should verify the actual delay for each session and keep failed configurations separate.

## Run the analysis checks

From this directory, use Python 3.9 or later. All dependencies are in the standard library.

```sh
python3 analyze.py
python3 -m unittest -v
```

[analyze.py](analyze.py) reconstructs the sample sizes, F statistics and effect sizes from [the aggregate tables](results.json). It checks the six confidence intervals and expresses each control comparison as delay minus baseline. The reported p-values come from the original analysis. These checks require no network access or raw session data.

## Source and credit

Kyon Winston-Bey, Omotayo Alle, Deinel Tiku, Murad Habtu and Nhandi Nyawela completed *Effect of Poisoned Commands in High-Interaction Honeypots* as a team at the University of Maryland. The distribution plot and statistical tables are from Appendix B of our final report. The Python checks and tests accompany this public edition.

The [original Tukey table](session-anova.png) reports an adjusted p-value of 0.0155 for the five-second condition versus baseline. The report narrative describes that comparison differently. This summary follows the numerical table and shows the intervals so readers can check the result directly.

This edition includes aggregate evidence only. Session logs, network identifiers, credentials and lab deployment scripts remain private.
