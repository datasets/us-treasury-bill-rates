# Provenance

`treasury-bill-rates.csv.gz` (sha256 086b006d9bdf94e00cead4dbe90d84f70d544ca221bfb19f8471ce09f41fd033): the Treasury's yearly CSV files of daily bill rates for 2002 to 2026, one after another, from https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/, type `daily_treasury_bill_rates`. Retrieved 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: work of the US federal government, in the public domain in the United States (17 USC 105).

Changes made: the years joined and put in date order, dates rewritten, columns given plain names. Left out: five days of 52-week rates in January and February 2002, long before that bill came back in June 2008, and an empty row for the holiday of 11 October 2010. No rate altered.
