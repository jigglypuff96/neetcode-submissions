class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)
        self.pts = set() #这里得是set 不然后面for loop 同一个点可能因为个数多 会loop多次
        

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1
        self.pts.add(tuple(point))

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x,y in self.pts:
            # if (abs(x-px) == abs(y-py)): # 好蠢啊！！！ 万一是0不就对角点和查询点重合了吗？
            if (abs(x-px) == abs(y-py)) and x != px and y != py:
                res += self.points[tuple([x,y])] * self.points[tuple([px,y])] * self.points[tuple([x,py])]
        
        return res
        
