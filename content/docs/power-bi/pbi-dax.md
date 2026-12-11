---
id: pbi-dax
title: DAX for analytics engineers
platform: power-bi
summary: Filter context and CALCULATE, variables, iterators, window functions, information functions, calculation groups, dynamic format strings, field parameters and DAX queries.
verified: 2026-12
---
DAX measures are evaluated in a **filter context** (slicers, rows and columns of the visual, filters). Most exam items test which function changes that context and how.

## Filter context and CALCULATE
tags: pbi.dax
> - **CALCULATE** evaluates an expression in a modified filter context; it is the only way to change filters inside a measure.
> - Boolean filters (`'Product'[Color] = "Red"`) **replace** filters on that column; wrap in **KEEPFILTERS** to intersect.
> - **REMOVEFILTERS / ALL** clear filters (share of total); **ALLSELECTED** keeps outer slicer filters (share of visible total).
> - Use **FILTER** as a CALCULATE argument only when the condition needs a measure or several columns.

| Need | Pattern |
| --- | --- |
| Sales for red products only | `CALCULATE([Sales], 'Product'[Color] = "Red")` |
| Keep the user's color filter too | `CALCULATE([Sales], KEEPFILTERS('Product'[Color] = "Red"))` |
| % of grand total | `DIVIDE([Sales], CALCULATE([Sales], REMOVEFILTERS('Product')))` |
| Months where a measure is positive | `CALCULATE([Sales], FILTER(VALUES('Date'[Month]), [Profit] > 0))` |
| Use an inactive relationship | `CALCULATE([Sales], USERELATIONSHIP(Sales[ShipDate], 'Date'[Date]))` |
| Apply a filter from an unrelated table | `CALCULATE([Sales], TREATAS(VALUES(Target[Region]), Geo[Region]))` |
| Safe division | `DIVIDE(a, b)` returns BLANK (or an alternate result) when b is 0 |

## Variables and iterators
tags: pbi.dax
> - **VAR ... RETURN**: evaluated once, where defined; reused values cost nothing extra; easier to debug.
> - A variable keeps its value even if RETURN changes the filter context.
> - **Iterators** (SUMX, AVERAGEX, MAXX, COUNTX, RANKX) evaluate an expression row by row over a table, then aggregate.
> - Use an iterator when the row-level expression combines columns: `SUMX(Sales, Sales[Qty] * Sales[Price])`.

```
Sales YoY % =
VAR PriorYear = CALCULATE([Sales], SAMEPERIODLASTYEAR('Date'[Date]))
RETURN DIVIDE([Sales] - PriorYear, PriorYear)
```

- **RANKX**(table, expression) ranks within the table you pass: `RANKX(ALL('Product'[Product]), [Sales])`.
- **TOPN**(n, table, expression) returns a table of the top rows; combine with CALCULATE for "sales of the top 5 products".
- Context transition: a measure (or CALCULATE) inside an iterator turns the current row into a filter.

## Window functions
tags: pbi.dax
> - **OFFSET**(delta, ...): one row relative to the current one; `-1` = previous (previous month, previous year).
> - **WINDOW**(from, type, to, type, ...): a range of rows; `1, ABS, 0, REL` = running total, `-2, REL, 0, REL` = 3-period moving window.
> - **INDEX**(position, ...): row at an absolute position (first, last with -1).
> - **ORDERBY** sets the sequence, **PARTITIONBY** restarts per group, **MATCHBY** identifies the current row.
> - **RANK** / **ROWNUMBER** number rows by an ORDERBY.

```
Prev Month Sales =
CALCULATE([Sales], OFFSET(-1, ALLSELECTED('Date'[Year], 'Date'[Month]), ORDERBY('Date'[Year], ASC, 'Date'[Month], ASC)))

Running Sales =
SUMX(WINDOW(1, ABS, 0, REL, ALLSELECTED('Date'[Year], 'Date'[Month]), PARTITIONBY('Date'[Year])), [Sales])
```

OFFSET returns an empty table when the shifted row doesn't exist (first month), so the measure returns BLANK there.

## Information functions
tags: pbi.dax
> - **ISINSCOPE**(col): is the column a grouping level here? Detects subtotal/total rows in a matrix.
> - **HASONEVALUE**(col): is the column filtered to exactly one value? Guard single-selection logic.
> - **SELECTEDVALUE**(col, alt): the single value in context, else alt (a filter function, built on HASONEVALUE).
> - **ISFILTERED** (direct filter) vs **ISCROSSFILTERED** (filtered directly or through relationships).
> - **ISBLANK**, **USERPRINCIPALNAME** (dynamic RLS), **SELECTEDMEASURE** and **ISSELECTEDMEASURE** (calculation items), **NAMEOF** (field parameters).

## Calculation groups, dynamic format strings and field parameters
tags: pbi.dax, pbi.calc
> - **Calculation group**: reusable calculation items (YTD, PY, YoY %) applied to any **explicit** measure via `SELECTEDMEASURE()`; creating one turns on **Discourage implicit measures**.
> - **Precedence** orders several calculation groups.
> - **Dynamic format string**: a DAX expression returning the format for one measure; the value stays numeric (unlike FORMAT, which returns text).
> - Calculation items can set their own format string expression (e.g. `#,##0.00%` for YoY %).
> - **Field parameters** (Modeling > New parameter > Fields): readers switch the measures or columns a visual uses with a slicer.

- Calculation groups are created in Model view (Calculation group button), TMDL view or external tools. After adding one, measures report the `variant` data type.
- Dynamic format strings and calculation groups use the same DAX patterns; the scope differs (one measure vs every measure).
- Field parameters are a calculated table of (display name, `NAMEOF` reference, order). They don't support implicit measures, AI visuals or Q&A; selecting nothing means all fields.

## DAX queries
tags: pbi.dax, fabric.ae-query
> - A DAX query starts with **EVALUATE** and returns a table; **DEFINE** adds query-scoped MEASURE/VAR.
> - **SUMMARIZECOLUMNS**(group columns, filters, "Name", expression) is the standard grouping query.
> - **DAX query view** (Desktop, service, Fabric portal) runs queries and can **update the model** with tested measures.
> - Performance Analyzer can copy a visual's query into DAX query view.

```
DEFINE
  MEASURE Sales[Avg Order] = DIVIDE([Sales], [Orders])
EVALUATE
  SUMMARIZECOLUMNS('Date'[Year], TREATAS({"West"}, Geo[Region]), "Avg order", [Avg Order])
ORDER BY 'Date'[Year]
```

- `EVALUATE TOPN(10, Customers, [Sales], DESC)` for top N; `EVALUATE FILTER(Product, Product[Color] = "Red")` for a filtered table; `CALCULATETABLE` applies filters to a table expression.
- Web DAX query view needs write permission on the model; results are capped (1,000,000 values per query).
