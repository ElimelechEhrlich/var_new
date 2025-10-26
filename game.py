def creat_card(rank:str, suite:str)->dict:
    ranks = {'1': 1,
            '2': 2,
            '3': 3,
            '4': 4,
            '5': 5,
            '6': 6,
            '7': 7,
            '8': 8,
            '9': 9,
            '10': 10,
            'J': 11,
            'Q': 12,
            'K': 13,
            'A': 14}
    suites = ['H','C','D','S']
    if rank in ranks and suite in suites:
        return {'rank': rank, 'suite': suite, 'value': ranks[rank]}
    
def compare_cards(p1_card: dict, p2_card: dict)->str:
    if p1_card > p2_card:
        return 'p1'
    elif p2_card > p1_card:
        return  'p2'
    elif p1_card == p2_card:
        return 'WAR'





