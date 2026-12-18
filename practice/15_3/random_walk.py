from random import choice

class RandomWalk:
    """랜덤워크 클래스"""
    
    def __init__(self, num_points=5000):
        """속성 초기화"""
        self.num_points = num_points
        
        # (0,0)에서 시작
        self.x_values = [0]
        self.y_values = [0]
        
    def fill_walk(self):
        """랜덤워크의 각 포인트를 계산합니다."""
        
        while len(self.x_values) < self.num_points:
            x_step = self.get_step()
            y_step = self.get_step()
            
            # 만약 움직임이 0 이라면 넘어가기
            if x_step == 0 and y_step == 0:
                continue
            
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step
            
            self.x_values.append(x)
            self.y_values.append(y)
    
    def get_step(self):
        """스텝을 계산합니다."""
        direction = choice([-1, 1])
        distance = choice([0, 1, 2, 3, 4, 5, 6, 7, 8])
        return direction * distance