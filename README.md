# Google Earth Engine Research Toolkit

**Experimental toolkit with offline and Code Editor examples**

The methodology below is a proposed design. The runnable example uses synthetic inputs.

## Research question

What conventions make small Earth Engine workflows easier to reproduce across projects?

## Proposed workflow

Start with explicit date windows and a dataset-free normalized difference example. Keep region, scale, band selection, and masks configurable when introducing sensor-specific examples. Document the expected contract of each module, including units and valid-pixel behavior.

## Validation and uncertainty

Check date boundaries offline and compare the constant-band calculation with its hand-calculated value in the Code Editor. For future imagery modules, verify masking and empty collections before adding export workflows.

## Prototype scope

The Python demo validates date windows. The Earth Engine example computes NDVI from constant synthetic bands.

## Next milestone

Add a focused module for one documented imagery product, with a small reproducible region and acquisition window.

## Run the workflow

Validate a CSV manifest of named, half-open date windows and emit a JSON plan for use in Earth Engine. The separate JavaScript example demonstrates a constant-band NDVI calculation.

The default input is the bundled synthetic sample. Pass a path to run against another file with the same format.

```sh
python workflow.py
python workflow.py examples/date_windows.csv
python -m unittest -v
```

The JSON report is written to standard output. Save it locally with `python workflow.py > report.json`. Keep any output derived from unpublished inputs in an ignored directory.

## Run the demo

The offline example uses Python 3.8 or later and the standard library.

```sh
python -m pip install -r requirements.txt
python demo.py
```

The console output illustrates behavior with synthetic values.

For the Earth Engine example, open the Earth Engine Code Editor in an authorized project and run `synthetic_ndvi.js`. The sample uses constant bands and has an expected normalized difference of 0.5.

## Repository layout

| Path | Purpose |
| --- | --- |
| `workflow.py` | Command-line input and reporting workflow |
| `examples/` | Synthetic input with documented schema |
| `test_workflow.py` | Tests for the sample and a boundary case |
| `demo.py` | Runnable synthetic example |
| `requirements.txt` | Python dependency declaration |
| `DATA.md` | Input and provenance notes |
| `synthetic_ndvi.js` | Earth Engine Code Editor demo |
| `data/`, `outputs/`, `private/` | Optional local directories ignored by Git |

## Data availability

The runnable examples supply their own synthetic values. See [DATA.md](DATA.md) for the planned inputs and provenance requirements.
