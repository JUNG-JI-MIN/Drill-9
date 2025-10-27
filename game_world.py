# game 내의 객체들의 생성 소멸
# world[0]에는 0번째 레이어 객체들
# world[1]에는 1번째 레이어 객체들
world = [[], [], []]

def add_object(o, death = 0):
    global world
    world[death].append(o)

# 게임 월드에 객체 리스트를 추가하는 함수
def add_objects(ol, death = 0):
    world[death] += ol # 리스트 더하기

# 게임 월드에서 객체를 삭제하는 함수
def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return
    raise ValueError("월드에 존재하지 않는 객체를 삭제 하려고 합니다.")

#게임 내 모든 객체를 업데이트
def update():
    global world
    for layer in world:
        for o in layer:
            o.update()
#게임 내 모든 객체를 렌더링
def render():
    global world
    for layer in world:
        for o in layer:
            o.draw()

