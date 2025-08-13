import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.manifold import TSNE
from kmodes.kprototypes import KPrototypes
import time


# -------------------------------
# Load and prepare the dataset
# -------------------------------
def load_data(filepath):
    df = pd.read_csv(filepath, encoding="utf-8")
    return df


def preprocess_data(df, numerical_vars, categorical_vars):
    df_copy = df.copy()
    df_copy[categorical_vars] = df_copy[categorical_vars].astype(str)

    scaler = StandardScaler()
    df_copy[numerical_vars] = scaler.fit_transform(df_copy[numerical_vars])

    df_ordered = df_copy[numerical_vars + categorical_vars]
    full_data = df_ordered.to_numpy(dtype=object)
    cat_indices = list(range(len(numerical_vars), full_data.shape[1]))

    return df_copy, full_data, cat_indices


# -------------------------------
# Elbow Method for Optimal K
# -------------------------------
def elbow_method(data, cat_indices, k_range=(2, 11)):
    costs = []
    ks = range(*k_range)
    start = time.time()

    for k in ks:
        print(f"Evaluating k = {k}...")
        kproto = KPrototypes(n_clusters=k, init='Cao', n_init=3, verbose=0, random_state=42)
        kproto.fit_predict(data, categorical=cat_indices)
        costs.append(kproto.cost_)

    end = time.time()
    print(f"\nTotal time: {end - start:.2f} seconds")

    plt.figure(figsize=(8, 5))
    plt.plot(ks, costs, 'bo-')
    plt.xlabel('Number of clusters (k)')
    plt.ylabel('Total cost (distortion)')
    plt.title('Elbow Method for K-Prototypes')
    plt.grid(True)
    plt.show()


# -------------------------------
# Run K-Prototypes Clustering
# -------------------------------
def run_kprototypes(data, cat_indices, k):
    kproto = KPrototypes(n_clusters=k, init='Cao', verbose=1, random_state=42, n_init=3)
    clusters = kproto.fit_predict(data, categorical=cat_indices)
    return clusters, kproto


# -------------------------------
# Cluster Summary
# -------------------------------
def describe_clusters(df, clusters, numerical_vars, categorical_vars):
    df['cluster'] = clusters

    print("\nCluster sizes:")
    print(df['cluster'].value_counts())

    print("\nAverage of numerical variables by cluster:")
    print(df.groupby('cluster')[numerical_vars].mean())

    for col in categorical_vars:
        print(f"\nDistribution of {col} by cluster:")
        print(pd.crosstab(df[col], df['cluster'], normalize='columns') * 100)


# -------------------------------
# Visualize with t-SNE
# -------------------------------
def visualize_clusters(df, clusters, numerical_vars):
    tsne_data = TSNE(n_components=2, random_state=42).fit_transform(df[numerical_vars])

    plt.figure(figsize=(10, 6))
    plt.scatter(tsne_data[:, 0], tsne_data[:, 1], c=clusters, cmap='Set1', alpha=0.7)
    plt.title('Clusters viewed with t-SNE')
    plt.xlabel('TSNE-1')
    plt.ylabel('TSNE-2')
    plt.colorbar(label='Cluster')
    plt.grid(True)
    plt.show()


# -------------------------------
# Main Pipeline
# -------------------------------
def main():
    FILE_PATH = r'C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_Clean3.csv'

    numerical_vars = ['age', 'grouped_education_years', 'monthly_income', 'weekly_hours', 'income_per_hour']
    categorical_vars = ['gender', 'education_level', 'state', 'zone', 'economic_sector',
                        'job_formality', 'occupational_position']

    df = load_data(FILE_PATH)
    df_processed, data, cat_indices = preprocess_data(df, numerical_vars, categorical_vars)

    # Step 1: Find optimal k using elbow method
    elbow_method(data, cat_indices, k_range=(2, 11))

    # Step 2: Run clustering (choose k manually)
    k = 4
    clusters, model = run_kprototypes(data, cat_indices, k)

    # Step 3: Summarize results
    describe_clusters(df_processed, clusters, numerical_vars, categorical_vars)

    # Step 4: Visualize clusters
    visualize_clusters(df_processed, clusters, numerical_vars)


# Run pipeline
if __name__ == "__main__":
    main()
