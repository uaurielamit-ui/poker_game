import data
import winn





def game():
    cards = data.creat_shufeld_card()
    player = data.diller(cards)
    comp = data.diller(cards)
    print (f"yor hand is: {data.print_card(player)}")
    moving_cards = data.if_cange()
    if moving_cards != False:
        data.make_change(player, moving_cards,cards)
    comp_change = data.computer_logic(comp)
    if comp_change != False:
        data.make_change(comp, comp_change,cards)
    winner = winn.find_winner(comp, player)
    print(f"your hand {player}")
    print(f"computer hand {comp}") 
    return winner
