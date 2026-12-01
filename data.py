from random import shuffle


def creat_shufeld_card():
    cards = []
    tipes = ["H", "C", "S","D" ]
    for t in tipes:
        for i in range (2,15):
            cards.append((i,t))
    shuffle(cards)
    return cards
            



def diller(cards):
    player = []
    for i in range(5):
        player.append(cards.pop())
    return sorted(player)



def print_card(cards):
    p_cards = []
    index = 1
    for c in cards:
        if c[0] == 11:
            p_cards.append(f"[{index}] J{c[1]}")
        elif c[0] == 12:
            p_cards.append(f"[{index}] Q{c[1]}")
        elif c[0] == 13:
            p_cards.append(f"[{index}] K{c[1]}")
        elif c[0] == 14:
            p_cards.append(f"[{index}] A{c[1]}")
        else:
            p_cards.append(f"[{index}] {c[0]}{c[1]}")
        index += 1
    return p_cards


def if_cange():
    ok = False
    while not ok:
        if_cange_c = input("if you wot to change card prres 1 else pres 2: ")
        if if_cange_c == "2":
            return False
        elif if_cange_c == "1":
            change = what_c() 
            return change

def what_c():
    ch_cards = []
    ok = False
    while not ok:
        changin_cards = input("enter the indexes of the card you wont to change max 3: ")
        changin_cards = changin_cards.split()
        if len(changin_cards) <= 3:
                for c  in changin_cards:
                    if c.isdigit() == True:
                        if int(c) <= 5 and int(c)>0:
                            ch_cards.append(int(c))
                if len(ch_cards) == len (changin_cards):
                    return ch_cards


def computer_logic(comp):
    compertion = comp[0][0]
    for c in comp:
        if c[0] != compertion:
            change_index = []
            for r in range(0,len(comp)):
                counter = 0 
                for c in comp:
                    if comp[r][0] == c[0]:
                        counter +=1
                if counter < 2:
                    change_index.append(r)
                    if r == 3:
                        return change_index
            if change_index == []:
                return False
            else:
                return change_index            

def make_change(player, moving_cards,cards:list):
    for m in moving_cards:
        player[m-1] = cards.pop()
    
