# Chunkr citation evaluation

Evaluate whether proposed citations point to labeled regions. The synthetic fixture repeats a caption on two pages and at two positions on one page. Text or position alone can accept the wrong citation.

    python -m pip install -r requirements.txt
    python -m unittest -v
    python evaluate.py output.json cases.json

The CLI validates either a Chunkr output object or a task response containing one with the open-source Chunkr SDK. Supply proposed segment IDs and expected page numbers and boxes in the output coordinate system. A citation passes when its page matches and intersection over union is at least 0.5. The fixture deliberately exits 1 and reports one pass plus wrong region, wrong page and missing segment.

Export your own output and labels using the same shape to evaluate upstream citation selection. The included test uses synthetic responses, exercises the actual SDK schema, and requires no credentials. It measures citation geometry only. It does not run OCR or benchmark parsing accuracy.

[Chunkr source and SDK](https://github.com/lumina-ai-inc/chunkr)
