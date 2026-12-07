import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("penguins")
df = df.dropna()

print("First 5 rows of the dataset:")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Species:", df['species'].unique())
print("Island:", df['island'].unique())

sns.histplot(data=df, x='body_mass_g', bins=20, color='steelblue')
plt.title('Distribution of Penguin Body Mass')
plt.xlabel('Body Mass (g)')
plt.ylabel('Frequency')
plt.show()

sns.kdeplot(data=df, x='flipper_length_mm', hue='species', fill=True)
plt.title('Flipper Length Shape by Species (KDE Plot)')
plt.xlabel('Flipper Length (mm)')
plt.show()

sns.histplot(data=df, x='bill_length_mm', hue='species', multiple='stack', palette='Set2')
plt.title('Bill Length Distribution by Species')
plt.xlabel('Bill Length (mm)')
plt.ylabel('Frequency')
plt.show()

corr = df.corr(numeric_only=True)
print("Correlation table:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap - Penguin Measurements')
plt.show()