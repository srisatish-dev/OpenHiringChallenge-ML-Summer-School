# Day 1: Data Literacy Notes

## 1. Data Categories
- **Structured Data:** Organized in rows and columns (e.g., CSV tables, relational databases).
- **Semi-Structured Data:** Uses tags or key-value hierarchies without a rigid table schema (e.g., JSON, XML).
- **Unstructured Data:** Raw text, images, audio, and video without a predefined tabular schema.

## 2. Variable Measurement Scales
- **Nominal:** Unordered categories (e.g., city, department).
- **Ordinal:** Ordered categories without fixed numeric intervals (e.g., low/medium/high).
- **Interval:** Numeric scale with equal intervals but no true zero (e.g., temperature in Celsius).
- **Ratio:** Numeric scale with equal intervals and a true zero (e.g., age, score, duration).

## 3. Data Quality Awareness
Before analyzing any dataset, check for:
1. **Missing values** (`None`, `NaN`, empty strings)
2. **Duplicate records**
3. **Inconsistent types or units** (e.g., `"85"` stored as string instead of integer `85`)
4. **Outliers** that skew the arithmetic mean compared to the median
