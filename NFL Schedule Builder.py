import numpy as np
import random 

#NFL Teams
#NFC West
seahawks = []
rams = []
niners = []
cardinals = []

#NFC North
bears = []
vikings = []
lions = []
packers = []

#NFC East
eagles = []
cowboys = []
giants = []
commanders = []

#NFC south 
panthers = []
buccaneers = []
saints = []
falcons = []

#AFC west
broncos = []
chiefs = []
chargers = []
raiders = []

#AFC North
ravens = []
bengals = []
browns = []
steelers = []

#AFC east
patriots = []
bills = []
jets = []
dolphins = []

#AFC south
titans = []
jaguars = []
colts = []
texans = []

NFC_west = ['seahawks','rams','niners','cardinals']
NFC_north = ['lions','bears','packers','vikings']
NFC_east = ['eagles','cowboys','giants','commanders']
NFC_south = ['panthers','buccaneers','saints','falcons']

AFC_west = ['chargers','chiefs','broncos','raiders']
AFC_north = ['ravens','bengals','browns','steelers']
AFC_east = ['bills','dolphins','jets','patriots']
AFC_south = ['jaguars','titans','colts','texans']

NFC_teams = [NFC_west, NFC_north, NFC_east, NFC_south]
AFC_teams = [AFC_west, AFC_north, AFC_east, AFC_south]


#name = "bears"
#print(globals()[name])
def remove_own_division(team_name):
    for i in range(len(NFC_teams)):
        if team_name in NFC_teams[i]:
            division = NFC_teams[i]
            NFC_teams.remove(division)
            break
    for i in range(len(AFC_teams)):
        if team_name in AFC_teams[i]:
            division = AFC_teams[i]
            AFC_teams.remove(division)
            break
def remove_own_team(team_name):
    for i in range(len(NFC_teams)):
        if team_name in NFC_teams[i]:
            new_divisional_array = NFC_teams[i].copy()
            new_divisional_array.remove(team_name)
            return new_divisional_array
        if team_name in AFC_teams[i]:
            new_divisional_array = AFC_teams[i].copy()
            new_divisional_array.remove(team_name)
            return new_divisional_array
    
def special_matchups_selector(team_name):
    special_matchups = []
    if len(AFC_teams)>len(NFC_teams):
        var = AFC_teams.copy()
        inv_var = NFC_teams.copy()
    else:
        var = NFC_teams.copy()
        inv_var = AFC_teams.copy()
    special_matchup1 = random.randint(0,len(var)-1)
    special_matchups.append(var[special_matchup1][random.randint(0,3)])
    var.remove(var[special_matchup1])
    special_matchup2 = random.randint(0,len(var)-1)
    special_matchups.append(var[special_matchup2][random.randint(0,3)])
    special_matchup3 = random.randint(0,len(inv_var)-1)
    special_matchups.append(inv_var[special_matchup3][random.randint(0,3)])
    return special_matchups

def matchup_selector(team_name):
    new_divisional_array = remove_own_team(team_name)
    remove_own_division(team_name)
    division_matchups = []
    afc_teams = random.randint(0,len(AFC_teams)-1)
    nfc_teams = random.randint(0,len(NFC_teams)-1)
    division_matchups.append(AFC_teams[afc_teams])
    division_matchups.append(NFC_teams[nfc_teams])
    AFC_teams.remove(AFC_teams[afc_teams])
    NFC_teams.remove(NFC_teams[nfc_teams])
    special_matchups = special_matchups_selector(team_name)
    return division_matchups,new_divisional_array,special_matchups

if __name__ == '__main__':
    
    team_name = input("Which NFL team would you like to build a schedule for?  ")
    if team_name not in globals():
        print('must be a valid NFL team!')
    else:
        division_matchups,divisional_games,special_matchups = matchup_selector(team_name)
        for i in range(4):
            print(divisional_games[i%3])
            print(division_matchups[0][i])
            print(division_matchups[1][i])
        for i in range(2):
            print(divisional_games[i+1])
            print(special_matchups[i])
        print(special_matchups[2])
        
