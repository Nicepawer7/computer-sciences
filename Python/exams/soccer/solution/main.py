import csv
import sys

SOCCER_FILE_SMALL = 'player_stats-small.csv'
SOCCER_FILE = 'player_stats.csv'
NUMERIC_FIELDS = ('birth_year', 'minutes', 'goals', 'assists', 'offsides', 'crosses',
                  'interceptions', 'tackles_won', 'pens_conceded', 'ball_recoveries',
                  'aerials_won', 'aerials_lost')

def get_players():
    #PLAYER_PARAMETERS = ('player', 'position', 'team', 'birth_year', 'minutes', 'goals', 'assists', 'offsides', 'crosses', 'interceptions', 'tackles_won', 'pens_conceded', 'ball_recoveries', 'aerials_won', 'aerials_lost')
    players = dict()
    try:
        with open(SOCCER_FILE, 'r') as csvfile:
            csvreader = csv.DictReader(csvfile)
            for row in csvreader: #per ogni riga della tabella 
                for key in NUMERIC_FIELDS: #per ogni elemento 
                    row[key] = int(row[key]) #dalla lista degli elementi che SO essere numeri, converto in int
                players[row['player']] = row #a ogni giocatore assegno una dict parameto:valore

    except OSError:
        print(f'Error: cannot read the file {SOCCER_FILE}')
        sys.exit(1)
    
    return players

def get_efficient_fw(players):
    highest_fw_efficiency = 0

    for player,parameter in players.items():
        if parameter['position'] == 'FW':
            goals = parameter['goals']
            minutes = parameter['minutes']
            assists = parameter['assists']
            offsides = parameter['offsides']
            forward_efficiency = (goals / minutes) + (assists / minutes) - (offsides/minutes)
            if forward_efficiency > highest_fw_efficiency:
                highest_fw_efficiency = forward_efficiency
                best_player = player
    print(f'{best_player} is the goat of FW players with {highest_fw_efficiency}')

def get_efficient_mf(players):
    highest_mf_efficiency = 0
    for player,parameter in players.items():
        if parameter['position'] == 'MF':
            interceptions = parameter['interceptions']
            ball_recoveries = parameter['ball_recoveries']
            assists = parameter['assists']
            crosses = parameter['crosses']
            minutes = parameter['minutes']
            try:
                midfield_efficiency = (interceptions + ball_recoveries + (assists / crosses) / minutes)
            except ZeroDivisionError:
                midfield_efficiency = (interceptions + ball_recoveries) / minutes

            if midfield_efficiency > highest_mf_efficiency:
                highest_mf_efficiency = midfield_efficiency
                best_player = player
    print(f'{best_player} is the goat of MF players')

def main():
    players = get_players() #dict (player: (parameters))
    get_efficient_fw(players=players)
    get_efficient_mf(players=players)

if __name__ == '__main__':
    main()
