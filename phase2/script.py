import pandas as pd
import time

df = pd.read_csv("PRSA_data.csv")

for _, row in df.iterrows():
    print(row.to_dict())      # one "sensor reading"
    time.sleep(0.5)           # wait half a second, like a real device