# Step5_setup.py  (or paste into a notebook cell)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud, STOPWORDS

pd.options.display.max_columns = 80
DATA_PATH = 'data/clean_metadata.csv'   # or 'data/metadata.csv' if you didn't run cleaning.py
