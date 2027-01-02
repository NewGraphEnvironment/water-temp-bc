# Findings — Water temperature days missing from December 2022 to August 2024 at up to 104 gauges (#42)

## Issue context

**If we do it:** the archive gets back about 46,000 days of water temperature at federal gauges, so everything that reads it has two more years to work with. **If we never do:** models and trends built on the archive keep a hole in 2023 and 2024 at up to 104 gauges.

## What we see

Compared on 2027-01-02, for water temperature (Parameter 5), with the Pacific Salmon Foundation's (PSF) copy of the same Environment Canada readings:

- From December 2022 to August 2024, PSF has days that `canonical/Parameter=5/` lacks at 58 to 104 gauges each month, 1,467 to 2,791 station-days a month.
- Before and after, almost none: 71 station-days in November 2022 and 30 in September 2024.
- Our gauges with readings fall from 137 in June 2022 to 103 in February 2023, and jump from 164 in July 2024 to 247 in August.
- On days both hold, 99.5 % agree within 0.1 °C, so it is the same record.
- The days were counted with at least 20 hourly readings each, as `wet_temp_daily()` counts them.

## Not known

Why. The dates suggest a join between the historic files and the first monthly snapshots, but that is a guess. Discharge (Parameters 6 and 47) has not been checked.

## Steps

1. Look in the raw historic files and snapshots for the missing readings: they may be there and dropped when `canonical/` was built.
2. If they are not, find whether Environment Canada can still supply them.
3. Put them back, and check the other parameters for the same gap.

## Done when

Each gauge's missing days are back in `canonical/`, or the reason they can't be is written down.

Relates to #19, #33


## Measured while planning (2027-01-02)

Sources: the public bucket, read anonymously; `canonical/Parameter=5/` as of the 2027-01-01 monthly run; a local copy of PSF's daily records, used for counts only. A "day" below has at least 20 distinct hours with a value from -1 to 35 °C, on a fixed UTC-8 day.

### The readings are in the bucket, unread

| folder under `data/eccc/` | files | ECCC's query window | read by `extract-eccc.R` |
|---|---|---|---|
| `TW_UnitValues_before_20220111` | 128 | to 2022-01-11 | yes |
| `TW_UnitValues_20220110_to_20221213` | 141 | to 2022-12-13 | yes |
| `TW_forBCstations_since20221216` | 139 | 2022-12-16 to 2023-08-04 | **no** |
| `WaterTemperature_BCstations_20221130_20241025zip 2` | 263 | 2022-11-30 to 2024-10-26 | **no** |

Both unread folders are parameter 5 only, one file per station, one header layout. Every file's row count equals its own `NumPoints`. Files with no readings: 6 in the first, 1 (08LF007) in the second.

### Why the gap has these dates

- The first ECCC dump ends 2022-12-16.
- The January 2024 web pull covers 129 stations in total, for every parameter. 1,351,000 of the 1,360,218 new readings (99.3 %), at 133 of 214 stations, belong to stations that pull never asked for.
- Canonical p5 stations per month: 141 in 2022-09, 108 in 2023-01, 165 in 2024-07, 251 in 2024-08. The web service appears to have started serving the extra stations in August 2024; that part is inferred from the counts.

Nothing was dropped when `canonical/` was built. The readings were never read in.

### The later dump against canonical

| canonical rows from | shared keys | equal | differ by more than 0.1 °C |
|---|---|---|---|
| 2022 ECCC dump | 7,406 | 7,079 | 327, all at 08EE020 (-3.41 to -3.13) |
| 2024-01 pull | 1,215,307 | 1,215,307 | 0 |
| 2025-05 file | 47,884 | 47,884 | 0 |
| 2025-07 file | 1,315,800 | 1,315,800 | 0 |
| first snapshot | 71,519 | 71,519 | 0 |

- Offset test: 99.99 % equal at zero shift, about 10 % at ±7 or ±8 h. The files carry `-08:00` and `-07:00` offsets, so parse the offset.
- 4,018,134 rows, no duplicate key, 1,360,218 keys new to canonical at 214 stations. Of the new ones 22,862 are outside -1 to 35 °C.
- `Approval` is `1` and `Symbol` is empty on every row.
- 08EE020's winter means in canonical: 0.8 °C in December 2019 and 0.9 in December 2020, then 3.9 in December 2021 and 3.8 in November 2022. The dump has 0.1 to 0.2 from 2022-11-30.
- Lines end in CRLF.

### What it adds

December 2022 to August 2024: **50,175 days at 132 stations**, 1,463 to 2,875 a month. September 2024 gains 91, October 72.

Against PSF: of 48,736 days PSF has and canonical lacks in the window (132 stations), 48,710 are filled, 8 are part days and 18 are still absent, at 6 stations. 48,554 of the filled days agree with PSF within 0.1 °C. These counts include 08HD032 from the smaller dump.

The 26 days still short, with the hours the archive would hold:

- 07EF004: 2022-12-01 to 2022-12-11, none.
- 08LG008: 2022-12-01, 02, 05, 06, 09, 10 and 11, none.
- 08EE004: 2022-12-07 to 2022-12-11, 5 to 13 hours.
- 08MF040 2023-07-20, 08LE027 2023-03-02 and 07FD001 2023-03-03, 19 hours each.

### The smaller dump

771,781 keys shared with the later one; 4,930 differ, all at 08EE020, where ECCC revised the record. 31,964 rows at 15 stations are only in the smaller one:

- 08HD032: 5,503 rows, 0.30 to 22.08 °C. It follows a continuous canonical record to 2022-12-13; after it canonical has 10 stray readings. The later dump has no file for it, and canonical has none of them.
- 08MC018: 4,262 rows from -20.91 to 47.58, 2,745 in range. The later dump holds the station without them, so ECCC dropped them.
- The other 13: almost all 99999 or impossible values. 08NM083 has 2 in range.

### Other parameters have a hole of their own

Stations per month in canonical:

| parameter | 2022-06 to 2023-09 | from 2023-10 |
|---|---|---|
| 46, level | 121 to 129 | 268 to 288 |
| 47, discharge | 117 to 119 | 240 to 258 |
| 6, daily discharge | 128 to 131 until 2022-12-16, then 1 | 239 to 254 |

Same cause: the January 2024 pull's 129 stations. No ECCC dump in the bucket holds 46 or 47. HYDAT (2026-07-17 release) has daily flows at 396 BC stations in 2023 and 387 in 2024.

### A second, older gap, outside this issue

PSF also has about 31,000 station-days from 2002 to 2010, at up to 17 stations a year, that canonical lacks. `data/eccc/WaterTemperature_1994to2016.mdb` is unread and is #5's subject.

### Traps met

- A multi-shift join over the raw timestamps did not finish in 5 minutes. On integer epochs, one shift per query, it takes seconds.
- `historic-fold-check.R` with a local store sets `exact <- TRUE`, which is wrong for a re-fold once monthly runs have added rows.
- `historic_normalize(exclude_matching =)` casts `Date` to a naked timestamp, so give it the raw files, not the normalized ones.
