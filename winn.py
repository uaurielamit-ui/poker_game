
def find_winner(comp, player):
    if_for = if_for_of_a(comp,player)
    if if_for == False:
        fool_h = if_fool_h(comp,player)
        if fool_h == False:
            falash = if_flash(comp,player)
            if not falash:
                duble = if_duble(comp, player)
                if duble == False:
                    return biggest(comp,player)
                else:
                    return duble
            else:
                return falash
        else:
            return fool_h
    else:
        return if_for


def find_cuan(hand:list,times:int,num = 0):
    rank = [h[0] for h in hand if h[0]!= num]
    for r in rank:
        if rank.count(r) == times:
            return r
    return 0


def if_for_of_a(comp:list,player:list):
    rank_c = find_cuan(comp,4)
    rank_p = find_cuan(comp,4)
    if rank_c > rank_p:
        return "computer"
    elif rank_c < rank_p:
        return "player"
    else:
        return False


def if_fool_h(comp,player):
    rank_c = find_cuan(comp,3)
    rank_p = find_cuan(comp,3)
    rank_c2 = find_cuan(comp,2,rank_c)
    rank_p2 = find_cuan(comp,2,rank_p2)

    if rank_c > rank_p and rank_c2 > 0:
        return "computer"
    elif rank_c < rank_p and rank_p > 0:
        return "player"
    elif rank_c > rank_p and rank_p2 == 0:
        return "computer"
    elif rank_p > rank_c and rank_c2 == 0:
        return "computer"
    else:
        return False

def if_flash(comp, player):
    if_comp = 0
    if_player = 0
    c_status = comp[0][1]
    p_status = player[0][1]
    for i in range(0,len(comp)):
        if comp[i][1] == c_status:
            if_comp += 1
        if player[i][1] == p_status:
            if_player += 1
    if if_comp == 5:
        if if_player != 5:
            return "computer"
    elif if_comp != 5:
        if if_player == 5:
            return "player"
    else:
        return False

def if_duble(comp,player):
    p_d1=find_cuan(player,2)
    c_d1=find_cuan(comp,2)
    p_d2=find_cuan(player,2,p_d1)
    c_d2=find_cuan(comp,2,c_d1)
    if p_d1 > c_d1 and p_d2 > c_d2  or p_d2 > 0 and c_d2 == 0 or p_d1 > c_d1 and c_d2 == 0:
        return "player"
    elif c_d1 > p_d1 and c_d2 > p_d2 or c_d2 > 0 and p_d2 == 0 or c_d1 > p_d1 and p_d2 == 0:
        return "computer"
    else: 
        return biggest(comp,player)


def biggest(comp,player):
    comp = sorted(comp, reverse= True)
    player = sorted(player, reverse= True)
    for i in range(0,len(player)):
        if comp[i][0]>player[i][0]:
            return "computer"
        elif player[i][0]> comp[i][0]:
            return "player"
        else:
            continue
    return "no winners"