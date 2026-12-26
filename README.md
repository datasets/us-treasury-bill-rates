Lending to the US government for three months paid 4.45% a year on 24 December 2026. That is the most since December 2024, and up from 3.6% in early January. This dataset has the rates on US Treasury bills, loans to the government of four weeks to a year, for each working day since January 2002.

Treasury bills are often used as the "risk-free" rate: what you can earn without lending to anyone less certain to pay.

## What stands out

- **Longer bills rose most in 2026.** Between 7 January and 24 December the four-week rate rose by 0.6 points and the one-year rate by 1.3 points. In January all seven paid about the same. Now a year pays 4.8% and four weeks 4.2%.
- **For most of 2009 to 2015 three-month bills paid almost nothing**, under 0.25% on 98% of days.
- **A few times lenders paid to lend.** The three-month rate was just below zero on six days in September and October 2015 and on 25 and 26 March 2020.
- **The three-month high since 2002 is 5.52%**, on 6 October 2023.

## Data

`data/daily.csv`: one row per working day. For each length of loan there are two figures:

- `yield_…`: the yearly return, which you can compare with a bond or a savings account.
- `discount_…`: the way bills are quoted in the market, a little lower.

## Caveats

- **These are market rates near the end of the day**, for the most recently auctioned bills. They are not the results of the auctions.
- **Not every bill existed throughout.** Figures start in June 2008 for the one-year bill, October 2018 for the 8-week, October 2022 for the 17-week and February 2025 for the 6-week. We left out five days of one-year rates from early 2002, which stand alone in the source.
- **Rates are not adjusted for inflation.**
- **Another dataset looks similar.** [The Treasury yield curve](https://datahub.io/core/us-treasury-yield-curve) goes back to 1990 and up to 30 years. Its short rates come from a fitted curve. The ones here are the quotes for actual bills, with their discount rates.

## Source and licence

US Department of the Treasury, [Daily Treasury Bill Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_bill_rates), retrieved 27 December 2026. US government work in the [public domain](https://www.usa.gov/government-copyright). We joined the yearly files and gave the columns plain names.

See also [Treasury bill auctions](https://datahub.io/core/us-treasury-auctions), [real Treasury yields](https://datahub.io/core/us-real-treasury-yields), [the Fed's interest rate](https://datahub.io/core/us-fed-funds-rate) and [US savings and CD rates](https://datahub.io/core/us-savings-and-cd-rates).

## Upkeep

Updated daily, Monday to Friday: a job fetches the Treasury's new figures and checks them before publishing. Figures quoted here and in the chart text are as of 24 December 2026.
