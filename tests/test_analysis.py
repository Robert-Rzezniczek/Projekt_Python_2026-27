import pandas as pd
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "..", "data", "health_fitness_dataset.csv")

if os.path.isfile(file_path):
    df = pd.read_csv(file_path, sep=',', header=0)
    print(df)
else:
    raise FileNotFoundError(f"Could not find {file_path}. Please call the boss.")
    quit()

summary = df[["age", "height_cm", "weight_kg", "daily_steps", "bmi", "resting_heart_rate", "fitness_level"]].describe()
print(summary)

pobiera = True
while pobiera:
    try:
        ile_wazysz = int(input("chlopie / szanowna pani, ile wazysz / pani wazy? "))
        pobiera = False
    except:
        TypeError(f"THATS NOT THE RIGHT DATA")

mediana_wagi = summary.loc["50%", "weight_kg"]
if ile_wazysz > mediana_wagi:
    print("jestes gruby / jest pani nieszczupła")
elif mediana_wagi:
    print("jestes szczuply / jest pani szczupła")
else:
    print("jestes idealny / jest pani idealna")



