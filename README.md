# UKWIR CIP app

This repo is a Streamlit app to show summary data from the UK Water Industry Research (UKWIR) [Chemicals Investigation Programme (CIP)](https://ukwir.org/review-and-extract-chemical-investigations-programme-data). It is largely intended for personal use, but you are free to use and adapt for your own purposes.

The data themselves are not provided, on the presumption that we are not allowed to freely redistribute (though a license is not explicitly provided by UKWIR). If you wish to use the code in this repo, you must download your own version of the data (or a subset of the data) and provide this via the `CIP_DATA_PATH` variable in a Streamlit `secrets.toml` file. We presume that the data are in the same columnar format as those downloaded from the UKWIR website (as of March 2026), but saved as a Parquet file.
