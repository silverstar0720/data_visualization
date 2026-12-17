import matplotlib.pyplot as plt
from pathlib import Path

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)

# 그래프 타이틀을 지정하고 축에 이름표 지정
ax.set_title("Squares Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Value of Squares", fontsize=14)

# 틱 이름표 크기를 지정합니다.
ax.tick_params(labelsize=14)

# 각 축의 범위를 지정합니다.
ax.axis([0, 1100, 0, 1_100_000])
# 축 표기법을 바꾸기
ax.ticklabel_format(style='plain')

path = Path('/Users/jeong-eunbyeol/Documents/scatter_plot.png')
plt.savefig(path, bbox_inches='tight')
plt.show()