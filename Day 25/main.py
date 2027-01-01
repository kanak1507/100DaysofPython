import csv
import pandas as pd
data = pd.read_csv("weather_data.csv")
data_dict = data.to_dict()
temp_data = data_dict["temp"]
print(len(temp_data))
sum_data = 0
temp_sum_data = temp_data.values()



for item in temp_sum_data:
    sum_data += item
print(sum_data/len(temp_data))

print(data["temp"].mean())
print(data["temp"].max())

print(data.condition)
print(data[data.day == "Tuesday"])

print(data[data.temp == data.temp.max()])

monday = data[data.day == "Monday"]
print(monday.temp)
print(monday.condition)


# with open("weather_data.csv") as weather_file:
#     weather_reader = weather_file.readlines()
#     weather_data = []
#     for line in weather_reader:
#         weather_data.append(line)
# print(weather_data)
# for item in weather_data:
#     print(item)
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperature = []
#     for row in data:
#         print(row[1])
#         if row[1] != "temp":
#             temperature.append(int(row[1]))
#     print(temperature)