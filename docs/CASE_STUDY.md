# FCPO Hedging Lab — hiring-manager brief

## The business question

A Malaysian crude palm oil producer holds physical inventory and worries that a falling spot price will reduce its value. Short FCPO futures can offset some of that exposure, but the hedge can introduce basis risk, cost and margin pressure. The decision is not simply “hedge everything”; it is how much risk to retain under explicit assumptions.

## What this project delivers

An offline, interactive research dashboard that compares unhedged inventory, a 1:1 short hedge and a rolling minimum-variance hedge. It adds a one-month historical VaR / expected-shortfall view, transparent paired and independent-shock stress scenarios, and a risk-budget estimate translated into inventory tonnes and whole FCPO contracts.

The design combines quantitative research with practical control questions:

- Does the hedge reduce volatility out of sample?
- When does it make the loss worse, and why?
- How sensitive is the result to lookback window, contract series and transaction cost?
- Given a monthly VaR budget, what inventory scale and approximate hedge size does the model imply?

## What the synthetic demonstration says

The seeded example contains 96 evaluation months. In its default C1 / 24-month / MYR 2 per tonne cost setting, the rolling hedge reduces monthly P&L variance by **74.3%**. It also has **32 months** in which net hedged P&L is worse than unhedged P&L. In one simulated basis-dislocation month, spot falls while futures rise, so the short hedge increases the inventory loss.

These figures demonstrate the analysis only. The dates and prices are simulated; they are not observed market performance and should never be presented as live trading results.

## Controls and method

- Estimate the hedge ratio from the previous 12, 24 or 36 monthly changes; use it only in the next interval.
- Compare all strategies over identical out-of-sample months and subtract an explicit round-trip cost.
- Compute empirical 95% and 99% one-month VaR and expected shortfall from realized out-of-sample rolling-hedge P&L.
- Stress the worst observed paired month, a doubled historical spot decline with futures flat, and a doubled historical futures rally with spot flat.
- Convert a user-entered VaR budget into a linear inventory capacity estimate, then round the implied FCPO hedge down to whole 25-tonne contracts.
- Keep synthetic data, user-supplied data provenance and model limitations visible in the interface.

## Interview walkthrough

1. Start with the producer's exposure and explain why the futures hedge has the opposite sign.
2. Show the walk-forward timing and explain how the design avoids using the current month's outcome to size that month's hedge.
3. Compare variance reduction with added-loss months; explain why lower volatility alone is not a complete risk objective.
4. Use the stress panel to explain basis risk and why an apparently effective hedge can fail in a dislocation.
5. Change the VaR budget and explain how the capacity and whole-contract estimate are derived.
6. Close with the validation plan: verified spot observations, actual futures contract identifiers and roll rules, documented data rights, realistic costs and margin.

## Resume-ready wording

**English**

> Built an interactive FCPO inventory-risk research dashboard with walk-forward hedge sizing, transaction-cost sensitivity, historical VaR/ES, basis-risk stress scenarios and VaR-budget-based contract sizing; documented look-ahead controls and synthetic-data limitations.

**中文**

> 构建棕榈油库存套保风控分析项目，采用滚动样本外回测比较套保策略，加入交易成本敏感性、历史 VaR/ES、基差压力情景及风险预算下的 FCPO 合约规模估算，并明确说明无前视偏差控制与模拟数据边界。

Use the numerical 74.3% result only with the explicit qualifier that it comes from the repository's synthetic seeded demonstration.

## Production validation still required

Replace the seeded simulation with permitted, provenance-documented spot and settlement data. Preserve observation timestamps, contract codes and roll decisions. Then reassess tail risk, stress outcomes, cost assumptions, margin needs and the capacity rule before making any real hedge recommendation.
