---
name: math
description: Arithmetic, percentages, statistics on number lists, prime checks.
keywords: [calculate, math, sum, percent, percentage, average, mean, median, prime, multiply, divide, plus, minus, statistics, "%"]
tools: [calculator, percentage, statistics_summary, is_prime]
---
# Math skill

## When to use
Any numeric computation. NEVER do arithmetic in your head: LLMs make mistakes. Always call a tool.

## Tool guide
- `calculator(expression)`: any arithmetic. For "15% of 240" send `0.15*240`.
- `percentage(part, whole)`: "what percent is X of Y".
- `statistics_summary(numbers)`: mean/median/min/max/stdev of a list.
- `is_prime(n)`: primality.

## Rules
1. Pass numbers, not words. 2. Report the final result in one clear sentence.
