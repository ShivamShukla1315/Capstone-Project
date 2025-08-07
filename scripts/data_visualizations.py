# import matplotlib.pyplot as plt
# import seaborn as sns

# def perform_eda(df):
#     # Clean the Churn column to ensure no extra categories
#     df = df[df['Churn'].isin([0, 1])]         # Keep only 0 and 1
#     df['Churn'] = df['Churn'].astype(int)     # Ensure integer type

#     # Optional: drop NaN values from key fields
#     df = df.dropna(subset=['Age', 'Tenure', 'Churn'])

#     # ==================== 1. Age Distribution ====================
#     plt.figure(figsize=(8, 5))
#     sns.histplot(df['Age'], kde=True, bins=15)
#     plt.title("Age Distribution")
#     plt.xlabel("Age")
#     plt.ylabel("Count")
#     plt.tight_layout()
#     plt.show()

#     # ==================== 2. Tenure Distribution ====================
#     plt.figure(figsize=(8, 5))
#     sns.countplot(data=df, x='Tenure')
#     plt.title("Tenure Distribution")
#     plt.xlabel("Tenure (Years)")
#     plt.ylabel("Count")
#     plt.tight_layout()
#     plt.show()

#     # ==================== 3. Churn Count ====================
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='Churn')
#     plt.title("Churn Count")
#     plt.xlabel("Churn")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # ==================== 4. Credit Card Ownership vs Churn ====================
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='HasCrCard', hue='Churn')
#     plt.title("Credit Card Ownership vs Churn")
#     plt.xlabel("Has Credit Card")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['No Card', 'Has Card'])
#     plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # ==================== 5. Correlation Heatmap ====================
#     plt.figure(figsize=(12, 10))
#     df_numeric = df.select_dtypes(include=['int64', 'float64'])
#     sns.heatmap(df_numeric.corr(), annot=True, cmap='coolwarm')
#     plt.title("Correlation Matrix")
#     plt.tight_layout()
#     plt.show()


# import matplotlib.pyplot as plt
# import seaborn as sns
# import numpy as np

# def perform_eda(df):
#     # Clean the Churn column to ensure no extra categories
#     df = df[df['Churn'].isin([0, 1])]         # Keep only 0 and 1
#     df['Churn'] = df['Churn'].astype(int)     # Ensure integer type

#     # Optional: drop NaN values from key fields
#     df = df.dropna(subset=['Age', 'Tenure', 'Churn'])

#     # ==================== 1. Age Distribution (updated) ====================
#     if "Age" in df.columns:
#         fig, ax = plt.subplots(figsize=(9, 5))
#         sns.histplot(df["Age"], bins=25, kde=True, ax=ax)
#         ax.set_title("Age Distribution")
#         ax.set_xlabel("Age")
#         ax.set_ylabel("Count")
#         plt.tight_layout()
#         plt.show()

#     # ==================== 2. Tenure Distribution ====================
#     plt.figure(figsize=(8, 5))
#     sns.countplot(data=df, x='Tenure')
#     plt.title("Tenure Distribution")
#     plt.xlabel("Tenure (Years)")
#     plt.ylabel("Count")
#     plt.tight_layout()
#     plt.show()

#     # ==================== 3. Churn Count ====================
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='Churn')
#     plt.title("Churn Count")
#     plt.xlabel("Churn")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # ==================== 4. Credit Card Ownership vs Churn ====================
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='HasCrCard', hue='Churn')
#     plt.title("Credit Card Ownership vs Churn")
#     plt.xlabel("Has Credit Card")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['No Card', 'Has Card'])
#     plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # ==================== 5. Correlation Heatmap (updated) ====================
#     numeric = df.select_dtypes(include=[np.number])
#     if numeric.shape[1] >= 2:
#         corr = numeric.corr()
#         fig, ax = plt.subplots(figsize=(12, 10))
#         sns.heatmap(
#             corr, annot=True, fmt=".2f", cmap="vlag", center=0,
#             square=True, ax=ax, cbar=True
#         )
#         ax.set_title("Correlation Matrix")
#         plt.tight_layout()
#         plt.show()

#     # ==================== 6. Balance vs Age - Hexbin + Regression ====================
#     if set(["Balance", "Age"]).issubset(df.columns) and df["Balance"].notna().any():
#         fig, ax = plt.subplots(figsize=(10, 7))
#         hb = ax.hexbin(df["Age"], df["Balance"], gridsize=45, cmap="Blues", mincnt=1)
#         cb = fig.colorbar(hb, ax=ax)
#         cb.set_label("Count")
        
#         # Regression line (on a sample for performance)
#         sample = df.sample(min(len(df), 2000), random_state=42)
#         sns.regplot(
#             x="Age", y="Balance", data=sample, scatter=False, ax=ax,
#             line_kws={"color": "orange", "lw": 2}
#         )
        
#         ax.set_xlabel("Age")
#         ax.set_ylabel("Balance")
#         ax.set_title("Balance vs Age (Hexbin + Trend)")
#         plt.tight_layout()
#         plt.show()


# import matplotlib.pyplot as plt
# import seaborn as sns
# import numpy as np

# def perform_eda(df):
#     # Clean Churn column
#     df = df[df['Churn'].isin([0, 1])]  # Keep only 0 and 1
#     df['Churn'] = df['Churn'].astype(int)  # Ensure integer type
#     df = df.dropna(subset=['Age', 'Tenure', 'Churn'])

#     sns.set_theme(style="whitegrid", palette="muted")  # Global theme

#     # 7 Balance by Churn - violin + box overlay
#     if set(["Balance", "Churn"]).issubset(df.columns):
#         fig, ax = plt.subplots(figsize=(8, 6))
#         sns.violinplot(x="Churn", y="Balance", data=df, inner=None, ax=ax, palette="Pastel1")
#         sns.boxplot(x="Churn", y="Balance", data=df, width=0.15,
#                     showcaps=True, boxprops={'zorder': 2, 'facecolor': 'white'},
#                     whiskerprops={'linewidth': 1.5}, ax=ax)
#         ax.set_title("Balance by Churn (Violin + Box)", fontsize=14, fontweight="bold")
#         ax.set_xticklabels(['Not Churned', 'Churned'])
#         plt.tight_layout()
#         plt.show()

#     # 1 Age Distribution (better histogram)
#     if "Age" in df.columns:
#         fig, ax = plt.subplots(figsize=(9, 5))
#         sns.histplot(df["Age"], bins=25, kde=True, ax=ax, color="skyblue", edgecolor="black")
#         ax.set_title("Age Distribution", fontsize=14, fontweight="bold")
#         ax.set_xlabel("Age")
#         ax.set_ylabel("Frequency")
#         plt.tight_layout()
#         plt.show()

#     # 2 Tenure Distribution
#     plt.figure(figsize=(8, 5))
#     sns.countplot(data=df, x='Tenure', palette="viridis")
#     plt.title("Tenure Distribution", fontsize=14, fontweight="bold")
#     plt.xlabel("Tenure (Years)")
#     plt.ylabel("Count")
#     plt.tight_layout()
#     plt.show()

#     # 3 Churn Count
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='Churn', palette="coolwarm")
#     plt.title("Churn Count", fontsize=14, fontweight="bold")
#     plt.xlabel("Churn")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # 4 Credit Card Ownership vs Churn
#     plt.figure(figsize=(6, 4))
#     sns.countplot(data=df, x='HasCrCard', hue='Churn', palette="Set2")
#     plt.title("Credit Card Ownership vs Churn", fontsize=14, fontweight="bold")
#     plt.xlabel("Has Credit Card")
#     plt.ylabel("Count")
#     plt.xticks(ticks=[0, 1], labels=['No Card', 'Has Card'])
#     plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
#     plt.tight_layout()
#     plt.show()

#     # 5 Balance vs Age - Hexbin + regression
#     if set(["Balance", "Age"]).issubset(df.columns) and df["Balance"].notna().any():
#         fig, ax = plt.subplots(figsize=(10, 7))
#         hb = ax.hexbin(df["Age"], df["Balance"], gridsize=45, cmap="Blues", mincnt=1)
#         cb = fig.colorbar(hb, ax=ax)
#         cb.set_label("Count")
#         sample = df.sample(min(len(df), 2000), random_state=42)
#         sns.regplot(x="Age", y="Balance", data=sample, scatter=False,
#                     ax=ax, line_kws={"color": "orange", "lw": 2})
#         ax.set_xlabel("Age")
#         ax.set_ylabel("Balance")
#         ax.set_title("Balance vs Age (Hexbin + Trend)", fontsize=14, fontweight="bold")
#         plt.tight_layout()
#         plt.show()

#     # 6 Correlation Heatmap (improved)
#     numeric = df.select_dtypes(include=[np.number])
#     if numeric.shape[1] >= 2:
#         corr = numeric.corr()
#         fig, ax = plt.subplots(figsize=(12, 10))
#         sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", center=0,
#                     square=True, ax=ax, cbar=True, linewidths=0.5)
#         ax.set_title("Correlation Matrix", fontsize=14, fontweight="bold")
#         plt.tight_layout()
#         plt.show()

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

def perform_eda(df, save_dir="eda_plots"):
    # Create folder to save plots
    os.makedirs(save_dir, exist_ok=True)

    # Clean Churn column
    df = df[df['Churn'].isin([0, 1])]  # Keep only 0 and 1
    df['Churn'] = df['Churn'].astype(int)  # Ensure integer type
    df = df.dropna(subset=['Age', 'Tenure', 'Churn'])

    sns.set_theme(style="whitegrid", palette="muted")  # Global theme

 
    # 1 Age Distribution 
    if "Age" in df.columns:
        fig, ax = plt.subplots(figsize=(9, 5))
        sns.histplot(df["Age"], bins=25, kde=True, ax=ax, color="skyblue", edgecolor="black")
        ax.set_title("Age Distribution", fontsize=14, fontweight="bold")
        ax.set_xlabel("Age")
        ax.set_ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(f"{save_dir}/age_distribution.png", dpi=300)
        plt.show()

    # 2 Tenure Distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x='Tenure', palette="viridis")
    plt.title("Tenure Distribution", fontsize=14, fontweight="bold")
    plt.xlabel("Tenure (Years)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(f"{save_dir}/tenure_distribution.png", dpi=300)
    plt.show()

    # 3 Churn Count
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='Churn', palette="coolwarm")
    plt.title("Churn Count", fontsize=14, fontweight="bold")
    plt.xlabel("Churn")
    plt.ylabel("Count")
    plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig(f"{save_dir}/churn_count.png", dpi=300)
    plt.show()

    # 4 Credit Card Ownership vs Churn
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='HasCrCard', hue='Churn', palette="Set2")
    plt.title("Credit Card Ownership vs Churn", fontsize=14, fontweight="bold")
    plt.xlabel("Has Credit Card")
    plt.ylabel("Count")
    plt.xticks(ticks=[0, 1], labels=['No Card', 'Has Card'])
    plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig(f"{save_dir}/credit_card_vs_churn.png", dpi=300)
    plt.show()

       # 5 Balance vs Age - Simple Scatter Plot (colored by Churn)
    if set(["Balance", "Age", "Churn"]).issubset(df.columns) and df["Balance"].notna().any():
        plt.figure(figsize=(10, 6))
        sample = df.sample(min(len(df), 2000), random_state=42)  # sample for clarity
        colors = sample['Churn'].map({0: 'steelblue', 1: 'tomato'})

        plt.scatter(sample["Age"], sample["Balance"], c=colors, alpha=0.6, edgecolors="k", linewidth=0.3)
        plt.title("Balance vs Age (Colored by Churn)", fontsize=14, fontweight="bold")
        plt.xlabel("Age")
        plt.ylabel("Balance")
        handles = [
            plt.Line2D([0], [0], marker='o', color='w', label='Not Churned',
                       markerfacecolor='steelblue', markersize=8, markeredgecolor='k'),
            plt.Line2D([0], [0], marker='o', color='w', label='Churned',
                       markerfacecolor='tomato', markersize=8, markeredgecolor='k')
        ]
        plt.legend(handles=handles, title="Churn")
        plt.tight_layout()
        plt.savefig(f"{save_dir}/balance_vs_age.png", dpi=300)
        plt.show()




    # 6 Correlation Heatmap (improved)
    numeric = df.select_dtypes(include=[np.number])
    if numeric.shape[1] >= 2:
        corr = numeric.corr()
        fig, ax = plt.subplots(figsize=(12, 10))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", center=0,
                    square=True, ax=ax, cbar=True, linewidths=0.5)
        ax.set_title("Correlation Matrix", fontsize=14, fontweight="bold")
        plt.tight_layout()
        plt.savefig(f"{save_dir}/correlation_matrix.png", dpi=300)
        plt.show()

 

     # 8 Estimated Salary Distribution by Churn (Boxplot with Pastel Colors)
    if set(['EstimatedSalary', 'Churn']).issubset(df.columns):
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="Churn", y="EstimatedSalary", palette="pastel")
        plt.title("Estimated Salary Distribution by Churn", fontsize=14, fontweight="bold")
        plt.xlabel("Churn")
        plt.ylabel("Estimated Salary")
        plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
        plt.tight_layout()
        plt.savefig(f"{save_dir}/estimated_salary_by_churn.png", dpi=300)
        plt.show()


 

    # 9 Products Owned vs Churn (Barplot)
    if set(["NumOfProducts", "Churn", "EstimatedSalary"]).issubset(df.columns):
        plt.figure(figsize=(8, 5))
        sns.barplot(
            data=df,
            x="NumOfProducts",
            y="EstimatedSalary",
            hue="Churn",
            palette="Set2",
            ci="sd"  # show standard deviation as error bars
        )
        plt.title("Products Owned vs Salary by Churn", fontsize=14, fontweight="bold")
        plt.xlabel("Number of Products")
        plt.ylabel("Estimated Salary")
        plt.tight_layout()
        plt.savefig(f"{save_dir}/products_vs_salary_churn.png", dpi=300)
        plt.show()



    # 10 IsActiveMember vs Churn
    if set(["IsActiveMember", "Churn"]).issubset(df.columns):
        plt.figure(figsize=(6, 4))
        sns.countplot(data=df, x='IsActiveMember', hue='Churn', palette="Set3")
        plt.title("Active Membership vs Churn", fontsize=14, fontweight="bold")
        plt.xlabel("Is Active Member")
        plt.ylabel("Count")
        plt.xticks(ticks=[0, 1], labels=['Inactive', 'Active'])
        plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
        plt.tight_layout()
        plt.savefig(f"{save_dir}/active_member_vs_churn.png", dpi=300)
        plt.show()

    