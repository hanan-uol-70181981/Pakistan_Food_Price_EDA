"""Reusable plotting helpers. The Streamlit app currently builds charts inline so all charts
are visibly connected to the same filtered dataframe. These functions are available for reuse."""
import matplotlib.pyplot as plt
import seaborn as sns

def set_theme():
    sns.set_theme(style="whitegrid", palette="crest")

def save_distribution(data, column, output_path):
    set_theme()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=data, x=column, kde=True, ax=ax)
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)
