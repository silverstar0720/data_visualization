import matplotlib.pyplot as plt

x_values = range(1, 5001)
y_values = [x**3 for x in x_values]

plt.style.use('seaborn-v0_8')

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=20)

# 이름표 부착
ax.set_title("Cube Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)

# 틱 사이즈 조절
ax.tick_params(labelsize=14)

# 각 축의 범위 조절
ax.axis([0, 5100, 0, 132_651_000_000])

# 눈금 이름표 스타일 변경
# ax.ticklabel_format(style='plain')

plt.show()