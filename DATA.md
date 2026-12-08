# Data availability

This starter ships with synthetic examples embedded in the source. No external input is required for the offline demo.

The examples use synthetic inputs. Future examples should identify collection versions, the region of interest, time bounds, and applicable provider terms.

For future inputs, record source, version or retrieval date, usage terms, transformations, and validation status in a local data register.

## Synthetic workflow fixture

`examples/date_windows.csv` uses label,start,end. It was written by hand to exercise the workflow and carries no field or experimental measurements.

| Field | Interpretation |
| --- | --- |
| label | Unique nonempty name for each time window. |
| start | Inclusive day in YYYY-MM-DD form. |
| end | Exclusive day in YYYY-MM-DD form, later than start. |
