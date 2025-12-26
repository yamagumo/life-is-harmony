# Life is Harmony

# Let's sing a song！！
def lets_sing_a_song():
    """
    そうさ人生は独りでは
    歌えない HaRMONY だから
    """
    voices = []          # たくさんの「コエ」
    heart = []           # 想いを乗せて
    stage = "Next Stage" # 行こうよ Next Stage！！

    # 想いを乗せて
    # 心重ねて
    voices.append("you")
    voices.append("me")
    heart.append("feeling")
    heart.append("feeling")

    return harmony(voices, heart, stage)


# Ha～
# 1、2、3、4！
def count_in():
    return ["1", "2", "3", "4"]


# La la la la… uh～ ah～
def humming():
    pass  


# 最初は上手く歌う自信がなくて
# 自分らしさも出せずいたけど

def beginning():
    confidence = 0
    myself = None

    # 気づけばたくさんの「コエ」がいつだって
    # 支えてくれる　何も怖くなんてないよね
    supporting_voices = ["voice" for _ in range(100)]
    confidence += len(supporting_voices)
    myself = "found"

    return confidence, myself


# ダイアモンドみたいな満開スマイルが
# 最高のステージ衣装なんだね
def stage_costume():
    smile = "diamond"
    costume = f"{smile}_smile"
    return costume


# さあ胸を張って！
def stand_proud():
    posture = "straight"
    return posture

def harmony(voices, heart, stage):
    """
    Let's sing a song！！
    そうさ人生は独りでは
    歌えない HaRMONY だから
    """
    if len(voices) <= 1:
        return None  

    # 想いを乗せて　心重ねて
    melody = zip(voices, heart)

    # 届けたいよ！
    deliver(melody)

    # 一つの歌がまた次の歌への
    # Prologue になる
    return prologue(stage)


def deliver(melody):
    pass  


def prologue(stage):
    """
    終わりじゃなくて
    また新しい「最高」の始まり
    """
    return f"Welcome to {stage}"


# La la la la… uh～ ah～
humming()


# みんなの「本気」が心に届いたら

def resonance():
    earnest = ["serious"] * 100
    something_is_born = sum(len(e) for e in earnest)

    # 歌いたい気持ちが溢れて困っちゃう
    desire_to_sing = float("inf")

    # 自分らしさもきっとそこに詰まってるんだね
    identity = "here"

    return desire_to_sing, identity


# 君とたどり着いたランウェイの上で
# 最高の BEAT 奏でたいでしょ
# さあ前を向いて！
def runway(you):
    beat = "最高"
    return f"{you} × {beat}"
    gaze = "down"
    gaze = "forward"



# Let's sing and dance！！

def sing_and_dance(you):
    """
    そうさ人生は独りじゃ
    もったいない大きな舞台
    """
    if you is None:
        return "still alone"

    # 君が隣で　笑ってくれて
    happiness = True

    # 小さな「コエ」が
    # 重なり合い気づけば響き始める
    voices = ["small_voice"] * 1000
    echo = "".join(voices)

    # 魔法みたいで
    # 奇跡みたいな「ワクワク」の物語
    story = "wonder"

    return echo, story


# ------------------------------------------------------------
# 桜　紫陽花　ひまわりにコスモス
# ------------------------------------------------------------
def seasons():
    flowers = [
        "sakura", "ajisai", "himawari", "cosmos",
        "momiji", "snow_flower"
    ]

    # 一年ぶん繋いだこの花束を
    bouquet = flowers * 1

    # もっと大きくずっと育てていこうね
    while True:
        bouquet.append("new_color")
        break  


# la la la～ uh～
# まだまだ行くよ！


# 大丈夫
# もう一人じゃない

def curtain_rises():
    alone = False

    # 気づいたら世界が輝き始めて
    world = "shining"

    # この劇場の　幕が上がった
    curtain = "up"

    return world, curtain


if __name__ == "__main__":
    count_in()
    beginning()
    stand_proud()
    lets_sing_a_song()

    # 「最高」のその先へ
    print("Let's sing a song！！")
    print("そうさ人生は独りでは")
    print("歌えない HaRMONY だから")
    print("想いを乗せて　心重ねて")
    print("届けたいよ！")

    print("Let's sing a song！！")
    print("一つの歌がまた次の歌への")
    print("Prologue になる")
    print("終わりじゃなくて")
    print("また新しい「最高」に会えたら")
    print("まだ行けるはず　繋いで行ける")
    print("「最高」のその先へ")
    print("行こうよ Next Stage！！")

    print("Ha～")
    print("1、2、3、4！")

    print("La la la la… uh～ ah～")
