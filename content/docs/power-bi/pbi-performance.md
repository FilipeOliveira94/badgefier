---
id: pbi-performance
title: Semantic model and report performance
platform: power-bi
summary: Performance Analyzer, DAX query view, data reduction, DAX optimization, aggregations and incremental refresh with real-time partitions.
verified: 2026-12
---
Start from the symptom: find the slow visual, see where its time goes (DAX query, DirectQuery, visual display), then fix the model, the measure or the report page.

## Finding slow visuals
tags: pbi.perf
> - **Performance Analyzer** (Optimize ribbon): Start recording, interact, Stop; per visual: **DAX query**, **Direct query**, **Visual display**, **Other**.
> - High **DAX query** time → tune the measure/model; high **Visual display** → simplify the visual; high **Other** → too many visuals queuing.
> - **Copy query** / **Run in DAX query view** to test the query alone.
> - Export the log as JSON to share it.

- **Other** includes waiting for other visuals on the shared thread: pages with dozens of visuals queue.
- Fewer visuals per page; move detail to **drillthrough** pages or tooltips.
- Use **Top N** filters and restrictive default filters on large tables.
- Test custom visuals; a slow one delays the whole page.
- In DirectQuery, enable **Assume referential integrity** where the data supports it and limit visuals that send many queries.

## Shrinking import models
tags: pbi.perf
> - Remove unused **columns** (biggest win) and **rows** (limit history).
> - Pre-aggregate facts with **Group by** when detail isn't needed.
> - Prefer Power Query/SQL columns over DAX **calculated columns**.
> - Disable **Auto date/time**; use one date table.
> - Disable **Enable load** for staging queries.

- High-cardinality columns (timestamps to the second, GUIDs, free text) compress poorly: split date and time, round, or drop.
- Numeric columns compress better than text; convert codes like `SO123456` to numbers when possible.
- Set large facts to DirectQuery with Import aggregations when the detail is rarely needed (composite model).
- Large models: enable the **large semantic model storage format**.

## Faster DAX
tags: pbi.perf, pbi.dax
> - Store repeated sub-expressions in **variables**: evaluated once.
> - Use **Boolean filters** (+ KEEPFILTERS) in CALCULATE instead of `FILTER(table, ...)`.
> - Use **DIVIDE** for safe division; avoid IFERROR/ISERROR patterns.
> - Iterate the smallest table possible (`VALUES(col)` instead of a fact table).
> - Avoid bi-directional relationships and many-to-many where a star schema works.

- Measures that return 0 instead of BLANK make visuals show every combination of rows (dense results, slower).
- Prefer `COUNTROWS(table)` over `COUNT(column)` to count rows.
- `SELECTEDVALUE(col)` instead of `IF(HASONEVALUE(col), VALUES(col))`.
- Check with DAX query view and Performance Analyzer before and after a change.

## Incremental refresh
tags: pbi.refresh, pbi.perf
> - Create Power Query parameters **RangeStart** and **RangeEnd** (Date/Time, exact names) and filter the date column `>= RangeStart` and `< RangeEnd`.
> - The filter must **fold** to the source, or every refresh reads all rows.
> - Policy: **archive** period (kept, not refreshed) + **incremental** period (reloaded each refresh).
> - Options: **Detect data changes** (refresh only partitions whose last-update value changed), **Only refresh complete days**, **Get the latest data in real time with DirectQuery** (hybrid table, Premium/PPU/Fabric).
> - After publishing, the model can't be downloaded as .pbix; manage partitions via the **XMLA endpoint**.

- Desktop loads only the RangeStart–RangeEnd window; the service creates partitions on the first refresh (slow), later refreshes touch only recent partitions.
- Use one boundary with `>=` and the other with `<` so rows are never loaded twice.
- Detect data changes uses a different column from the partition date (e.g. LastUpdated).
- Republishing from Desktop replaces partitions and data; use ALM Toolkit or TMSL for metadata-only changes.
- XMLA lets you refresh individual partitions (for example, one backdated month) without reloading history.
- Direct Lake models don't use incremental refresh: framing is already incremental.
