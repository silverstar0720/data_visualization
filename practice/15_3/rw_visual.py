import matplotlib.pyplot as plt

from random_walk import RandomWalk

while True:
    rw = RandomWalk()
    rw.fill_walk()

    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(15,9))
    point_numbers = range(rw.num_points)
    # ax.scatter(rw.x_values, rw.y_values,
    #         c=point_numbers, cmap=plt.cm.Blues,
    #         edgecolors='none',
    #         s=15)
    ax.plot(rw.x_values, rw.y_values, linewidth=3)
    
    # 시작점과 끝점 강조
    ax.scatter(0, 0, c='green', edgecolors='none', s=100)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none',
               s=100)
    # 축 제거하기
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    
    ax.set_aspect('equal')
    plt.show()
    
    keep_running = input('더 보실래요? (y/n): ')
    if keep_running == 'n':
        break