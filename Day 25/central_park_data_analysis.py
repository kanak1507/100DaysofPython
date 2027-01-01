import pandas
import pandas as pd
data = pd.read_csv("Squirrel_Data.csv")
gray_squirrels = len(data[data["Primary Fur Color"] == "Gray"])
cinnamon_squirrels = len(data[data["Primary Fur Color"] == "Cinnamon"])
black_squirrels = len(data[data["Primary Fur Color"] == "Black"])
print(gray_squirrels)
print(cinnamon_squirrels)
print(black_squirrels)
data_dict = {
    "Fur Color": ["Gray", "Cinnamon", "Black"],
    "Count":[gray_squirrels, cinnamon_squirrels, black_squirrels]
}
df = pandas.DataFrame(data_dict)
df.to_csv("Squirrel_Data_1.csv")