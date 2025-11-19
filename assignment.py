"""
Задание 8: Анализ датасета Wine Quality - ШАБЛОН
Цель: Анализ качества вина - регрессионная и классификационная задача

ЗАДАЧИ:
1. Загрузить данные в load_data()
2. Анализировать целевую переменную в target_analysis()
3. Вычислить статистику признаков в feature_statistics()
4. Визуализировать распределение качества в visualize_target()
5. Визуализировать распределение признаков в visualize_features()
6. Создать scatter plots признаков vs качества в scatter_quality_relationships()
7. Вычислить корреляции в correlation_analysis()
8. Провести анализ по категориям качества в quality_categories_analysis()
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datasets import load_dataset
import os

plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


def load_data():
    """Загрузить датасет Wine Quality"""
    try:
        ds = load_dataset("mnemoraorg/wine-quality-6k4", split="train")
        df = pd.DataFrame(ds)
        return df
    except Exception as e:
        raise RuntimeError(
            "Не удалось загрузить датасет через datasets.load_dataset: " + str(e)
        )


def target_analysis(df):
    """Анализ целевой переменной (качество вина)"""
    # TODO: Найти столбец 'quality'
    # TODO: Вывести распределение качеств
    # TODO: Вычислить статистику (среднее, медиана, стд, мин, макс)
    if 'quality' not in df.columns:
        raise KeyError("Столбец 'quality' не найден в переданном DataFrame")

    counts = df['quality'].value_counts().sort_index()
    stats = {
        'mean': float(df['quality'].mean()),
        'median': float(df['quality'].median()),
        'std': float(df['quality'].std()),
        'min': int(df['quality'].min()),
        'max': int(df['quality'].max()),
        'counts': counts.to_dict()
    }

    print('\nTarget (quality) distribution:')
    print(counts)
    print('\nTarget statistics:')
    for k, v in stats.items():
        if k != 'counts':
            print(f" - {k}: {v}")

    return stats


def feature_statistics(df):
    """Вычислить статистику по физико-химическим свойствам"""
    # TODO: Для каждого числового признака вычислить:
    # - Среднее, стандартное отклонение
    # - Минимум, максимум
    numeric = df.select_dtypes(include=[np.number]).copy()
    stats = numeric.agg(['mean', 'std', 'min', 'max']).transpose()
    print('\nFeature statistics (first 10 rows):')
    print(stats.head(10))
    return stats


def visualize_target(df):
    """Визуализировать распределение качества"""
    # TODO: Создать столбчатую диаграмму по качествам
    # TODO: Создать KDE график
    # TODO: Сохранить как 08_wine_quality_target_distribution.png
    if 'quality' not in df.columns:
        raise KeyError("Столбец 'quality' не найден в переданном DataFrame")

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    sns.countplot(x='quality', data=df, palette='viridis')
    plt.title('Quality counts')

    plt.subplot(1, 2, 2)
    sns.kdeplot(df['quality'], fill=True)
    plt.title('Quality KDE')

    fname = '08_wine_quality_target_distribution.png'
    plt.tight_layout()
    plt.savefig(fname)
    plt.close()
    print(f"Saved target distribution plot to {fname}")
    return fname


def visualize_features(df):
    """Визуализировать распределение признаков"""
    # TODO: Для каждого физико-химического свойства создать гистограмму
    # TODO: Расположить в сетке 2x4
    # TODO: Сохранить как 08_wine_quality_features_distribution.png
    numeric = df.select_dtypes(include=[np.number]).drop(columns=['quality'], errors='ignore')
    features = numeric.columns.tolist()
    n = min(len(features), 8)
    selected = features[:n]

    fig, axes = plt.subplots(2, 4, figsize=(14, 7))
    axes = axes.flatten()
    for i, feat in enumerate(selected):
        sns.histplot(df[feat].dropna(), bins=30, ax=axes[i], kde=True, color='tab:blue')
        axes[i].set_title(feat)

    for j in range(i+1, len(axes)):
        axes[j].axis('off')

    fname = '08_wine_quality_features_distribution.png'
    plt.tight_layout()
    plt.savefig(fname)
    plt.close()
    print(f"Saved features distribution plot to {fname}")
    return fname


def scatter_quality_relationships(df):
    """Scatter plots признаков относительно качества"""
    # TODO: Для каждого из первых 6 признаков создать scatter plot
    # TODO: Расположить в сетке 2x3
    # TODO: Сохранить как 08_wine_quality_vs_features.png
    numeric = df.select_dtypes(include=[np.number]).drop(columns=['quality'], errors='ignore')
    features = numeric.columns.tolist()
    n = min(len(features), 6)
    selected = features[:n]

    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    axes = axes.flatten()
    for i, feat in enumerate(selected):
        axes[i].scatter(df[feat], df['quality'], alpha=0.6)
        axes[i].set_xlabel(feat)
        axes[i].set_ylabel('quality')
        axes[i].set_title(f'{feat} vs quality')

    for j in range(i+1, len(axes)):
        axes[j].axis('off')

    fname = '08_wine_quality_vs_features.png'
    plt.tight_layout()
    plt.savefig(fname)
    plt.close()
    print(f"Saved scatter plots to {fname}")
    return fname


def correlation_analysis(df):
    """Анализ корреляций с качеством"""
    # TODO: Вычислить корреляцию каждого признака с качеством
    # TODO: Вывести корреляции
    # TODO: Создать горизонтальную диаграмму корреляций
    # TODO: Сохранить как 08_wine_quality_correlation_bars.png
    if 'quality' not in df.columns:
        raise KeyError("Столбец 'quality' не найден в переданном DataFrame")

    numeric = df.select_dtypes(include=[np.number])
    corrs = numeric.corr()['quality'].drop('quality').sort_values()
    print('\nCorrelations with quality:')
    print(corrs)

    plt.figure(figsize=(8, max(4, 0.3 * len(corrs))))
    corrs.plot(kind='barh', color='coral')
    plt.title('Feature correlations with quality')
    plt.xlabel('Pearson correlation')
    fname = '08_wine_quality_correlation_bars.png'
    plt.tight_layout()
    plt.savefig(fname)
    plt.close()
    print(f"Saved correlation bars to {fname}")
    return fname


def quality_categories_analysis(df):
    """Анализ качества по категориям"""
    # TODO: Разделить качество на категории (Low, Medium, High)
    # TODO: Вывести распределение категорий
    # TODO: Создать boxplots топ признаков по категориям качества
    # TODO: Сохранить как 08_wine_quality_by_category.png
    if 'quality' not in df.columns:
        raise KeyError("Столбец 'quality' не найден в переданном DataFrame")

    # Define categories based on quantiles
    q1 = df['quality'].quantile(0.33)
    q2 = df['quality'].quantile(0.66)

    def cat(x):
        if x <= q1:
            return 'Low'
        if x <= q2:
            return 'Medium'
        return 'High'

    df = df.copy()
    df['quality_cat'] = df['quality'].apply(cat)
    counts = df['quality_cat'].value_counts()
    print('\nQuality categories distribution:')
    print(counts)

    # Boxplots for top 4 features by absolute correlation with quality
    numeric = df.select_dtypes(include=[np.number]).drop(columns=['quality'], errors='ignore')
    corrs = numeric.corrwith(df['quality']).abs().sort_values(ascending=False)
    top_feats = corrs.index[:4].tolist()

    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='quality_cat', y=top_feats[0])
    plt.title(f'Boxplot {top_feats[0]} by quality category')
    fname = '08_wine_quality_by_category.png'
    plt.tight_layout()
    plt.savefig(fname)
    plt.close()
    print(f"Saved category boxplot to {fname}")
    return fname


def main():
    """Главная функция"""
    print("=" * 60)
    print("ЗАДАНИЕ 8: EXPLORATORY DATA ANALYSIS - WINE QUALITY DATASET")
    print("=" * 60)

    df = load_data()
    print(f"\nДатасет загружен. Размер: {df.shape}")
    print("\nПервые 5 строк:")
    print(df.head())

    target_analysis(df)
    feature_statistics(df)

    visualize_target(df)
    visualize_features(df)
    scatter_quality_relationships(df)
    correlation_analysis(df)
    quality_categories_analysis(df)

    print("\n" + "=" * 60)
    print("Анализ завершен!")
    print("=" * 60)


if __name__ == "__main__":
    main()
