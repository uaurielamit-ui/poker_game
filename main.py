import move

def main():
    print("="*30)
    print("     ***POKER GAME***")
    print("="*30)
    history ={"hand": 0, "player":0,"computer":0}
    for i in range(3):
        print(f"Hand {history["hand"]} of 10 | Score you:{history["player"]} computer: {history["computer"]}")
        winner = move.game() 
        history["hand"] += 1
        history[winner] += 1
        if history["player"] == 6 or history["computer"] == 6:
            break
    print(f"the end!  you have {history["player"]} points and the computer have: {history["computer"]}points")



main()