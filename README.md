# Spotify Mood Recommender

Find tracks with similar audio features across **1,204,025 songs**. Choose a song and two features, such as energy and danceability, to get up to ten recommendations. Built by Deven Panchal and Kevin Wang for USC DSCI 551.

[Run in Colab](https://colab.research.google.com/github/devenpal/SpotifyRecommender/blob/main/dcsi551.ipynb) · [Preview the notebook](dcsi551.ipynb) · [Read the project report](551_Final_Report.pdf)

## Try it

1. Open Colab and run all cells. The default example starts with “Testify”.
2. Change `SONG` and `FEATURES` in the setup cell and rerun. Song titles ignore case. Duplicate titles resolve to the first track ID in sorted order.
3. Check the number of tracks loaded. If the download fails, the notebook explains the fallback and uses five tracks. To skip the catalog download, set `DEMO_ONLY = True`.

The [Kaggle snapshot](https://www.kaggle.com/datasets/rodolfofigueroa/spotify-12m-songs) contains 24 columns. The notebook verifies the downloaded CSV with SHA-256. Set `CSV_PATH` to use a local copy. Allow 450 MB of free disk space plus working memory for pandas and Spark.

## Method and limits

The widgets explore the first 1,000 tracks. PySpark builds vectors from two selected features across the loaded catalog and uses locality-sensitive hashing for approximate nearest-neighbor search. Similarity reflects those features only. The catalog ends in 2020.

## Reproduce the checks

With Python 3.12 and Java 17 installed, run these commands from the project root.

```sh
python -m pip install -r requirements-test.txt
python check_notebook.py
```

The smoke test renders the notebook and executes the five-track example. It checks the four returned neighbors and exclusion of the seed song. It does not measure listener preference.
