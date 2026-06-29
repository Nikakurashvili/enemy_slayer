# this is an text based rpg game
# where you defeat enemies, steal their gold and their items
import os
import time
import random

def screen_display(x):
    os.system('cls')
    print()
    print()
    print(x.center(42))
    print()
    print()
    time.sleep(2)

shop_items = [

            {'name':'milk', 'type':'consumable', 'value':30, 'price': 50},
            {'name':'health_potion', 'type':'consumable', 'value':50, 'price': 70},
            {'name':'light_saber', 'type':'weapon', 'value':80, 'price': 500},
            {'name':'darth_vader_mask', 'type':'helmet', 'value':60, 'price': 300},
                    
            {'name':'compound_v', 'type':'weapon', 'value':100, 'price': 1000},

            {'name':'blaster', 'type':'weapon', 'value':50, 'price': 200},

            {'name':'dual_light_saber', 'type':'weapon', 'value':60, 'price': 300},

            {'name':'toxic_waist', 'type':'consumable', 'value':-50, 'price': 0},
            {'name':'bomb', 'type':'weapon', 'value':50, 'price': 200},
            
            {'name':'temporary_v', 'type':'weapon', 'value':50, 'price': 200},
            {'name':'octopus', 'type':'consumable', 'value':-10, 'price': 0},

            {'name':'sword', 'type':'weapon', 'value':40, 'price': 100},
            {'name':'shield', 'type':'defense', 'value':50, 'price': 150},

            {'name':'lucille', 'type':'weapon', 'value':20, 'price': 50},
            {'name':'leather_jacket', 'type':'cloth', 'value':0, 'price': 50},


]
# 4x


# types:
# consumable
# weapon
# defense
# helmet
# cloth

defeated_enemies = []

inventory = [{'name':'sword', 'type':'weapon', 'value':40},
             {'name':'shield', 'type':'defense', 'value':50},
             {'name':'health_potion', 'type':'consumable', 'value':50}
             ] # max 5 values

screen_display('welcome warrior!')
screen_display('here are your first items!')
for i in inventory:
    if i['name'] == 'health potion':
        screen_display('and')
        screen_display(i['name'])
    else:
        screen_display(i['name'])
screen_display('get ready for battle!')



player_stats = {'health':100, 
                'attack': 40, 
                'defense': 50, 'gold':100,
                'name':'you', 
                
                'line1':random.choice(['who the hell are you?', 
                'who are you sopposed to be?', 
                'what kind of animal are you?']),
                
                'line2':random.choice(['you\'re a dead man', 
                'i\'m not afraid of you', 
                'let\'s rumble']),

                'running line':random.choice(['i\'m fast as fuck boy', 
                'time to get out of here', 
                'i\'m out'])
                }


enemies = [
            {'health':100, 'attack': 80, 'defense': 60, 'gold':2000,
            'name':'darth vader', 
            'find place':'you were wondering in the space when you came across darth vader',
            'inventory': [{'name':'light_saber', 'type':'weapon', 'value':80},
                          {'name':'darth_vader_mask', 'type':'helmet', 'value':60}
                          ],

            'line1':random.choice(['i am darth vader', 
            'i\'m the one you\'ll never forget', 
            'i\'m the last thing you\'ll ever see in your life']),
            
            'line2':random.choice(['I find your overconfidence foolish!', 
            'Be careful not to choke on your aspirations', 
            'you will die braver than the most']),
            
            'running line':'perhaps i overestimated your powers'},



            {'health':100, 'attack': 50, 'defense': 80, 'gold':1500,
            'name':'soldier boy', 
            'find place':'some guy is making out with a granny, damn it\'s soldier boy',
            'inventory': [{'name':'compound_v', 'type':'weapon', 'value':100}],

            'line1':random.choice(['non of your business you cumsucker', 
            'hello i\'m soldier boy']),
            
            'line2':random.choice(['buddy the queen sat on this face. it\'s a national fucking treasure']),
            
            'running line':'yeah, go fuck your face'},



            {'health':100, 'attack': 70, 'defense': 50, 'gold':1200,
            'name':'homelander', 
            'find place':'wait who is that guy milking the cow? damn it\'s homelander',
            'inventory': [{'name':'compound_v', 'type':'weapon', 'value':100},
                          {'name':'milk', 'type':'consumable', 'value':30}],

            'line1':random.choice(['oh william what a surprice']),
            
            'line2':random.choice(['haha alright!', 'yamurss!', 'delllitios!']),
            
            'running line':'hahahah ha!'},



            {'health':100, 'attack': 50, 'defense': 40, 'gold':1100,
            'name':'megatron', 
            'find place':'you were wondering around the cybetron and came across lord megatron',
            'inventory': [{'name':'blaster', 'type':'weapon', 'value':50}],

            'line1':random.choice(['i\'m lord megatron, supreme leader of the decepticons']),
            
            'line2':random.choice(['hahaha, so let be it']),
            
            'running line':'run like a corawdly dog'},



            {'health':100, 'attack': 70, 'defense': 30, 'gold':1000,
            'name':'general grievous', 
            'find place':'oh it\'s a jedi, why does he have 2 light sabers? fuck it\'s grievous..',
            'inventory': [{'name':'light_saber', 'type':'weapon', 'value':80},
                          ],

            'line1':random.choice(['i am your doom', 
            'i\'m the one who slaid kings, i have murdered legends!!', 
            'I am the instrument of your destruction. Your Republic is falling, your Jedi protectors are dead, hahahah']),
            
            'line2':random.choice(['you are a fool!']),
            
            'running line':'run, jedi run hahahaha'},



            {'health':100, 'attack': 60, 'defense': 0, 'gold':900,
            'name':'darth maul', 
            'find place':'you were wondering in undergroud(why tf are you even there) when you came acroos siper like creature, \nwait.. is it darth maul?',
            'inventory': [{'name':'dual_light_saber', 'type':'weapon', 'value':60},
                          ],

            'line1':random.choice(['where is kenobi!!']),
            
            'line2':random.choice(['where is kenobi!!']),
            
            'running line':'perhaps you weren\'t kenobi'},



            {'health':100, 'attack': 50, 'defense': 0, 'gold':800,
            'name':'joker', 
            'find place':'you were wondering in the streets of gotham(seriously why is this guy going everywhere), car pools of some clown gets out, that\'s joker🤡',
            'inventory': [{'name':'toxic_waist', 'type':'consumable', 'value':-50, 'price': 0},
                        {'name':'bomb', 'type':'weapon', 'value':50, 'price': 200},
                          ],

            'line1':random.choice(['i\'m the one who will make you laugh😆']),
            
            'line2':random.choice(['why so serious?']),
            
            'running line':'oh come on we were having a such a great time'},



            {'health':100, 'attack': 20, 'defense': 30, 'gold':700,
            'name':'the deep', 
            'find place':'wait is that guy fucking an octopus? oh shoot it\'s deep',
            'inventory': [{'name':'temporary_v', 'type':'weapon', 'value':50, 'price': 200},
                        {'name':'octopus', 'type':'consumable', 'value':-10, 'price': 0},
                          ],

            'line1':random.choice(['i\'m the peak of human evolution, i am the sigma']),
            
            'line2':random.choice(['real eyes realize real lies']),
            
            'running line':'yeah run, i\'m the peak of human evolution and you\'re just a capibarnia'},



            {'health':100, 'attack': 20, 'defense': 0, 'gold':600,
            'name':'negan', 
            'find place':'you are having a walk in the forest, someone whistles, damn that\'s negan',
            'inventory': [{'name':'lucille', 'type':'weapon', 'value':20},
                          {'name':'leather_jacket', 'type':'cloth', 'value':0}
                          ],

            'line1':random.choice(['does it really matter?', 
            'oh boy you\'r gonna find out soon', 
            'just some guy with a bat']),
            
            'line2':random.choice(['hot diggity dog!', 
            'lucille is thirsty... she is a vampire bat!', 
            'you are one scary little kid']),
            
            'running line':'pissin our pants yet? boy, do i have feeling we\'re getting close'},
            ]


while True:
    
    enemy = random.choice(enemies)

    item_types = {'weapon', 'consumable', 'defense', 'helmet', 'cloth'}
    screen_display(enemy['find place'])
    if enemy['name'] == 'joker' or enemy['name'] == 'darth maul':
        time.sleep(1.5)
    time.sleep(1.5)

    def dialog(player, enemy):
        os.system('cls')
        if enemy['name'] == 'homelander':
            print(f"{player['name']}: oi cunt")
        else:
            print(f"{player['name']}: {player['line1']}")
        time.sleep(2.5)
        print(f"{enemy['name']}: {enemy['line1']}")
        time.sleep(2.5)
        if enemy['name'] == 'soldier boy':
            print(f"{player['name']}: oh boy, i\'m gonna smash in that pretty face")
        elif enemy['name'] == 'homelander':
            print(f"{player['name']}: i brought you sum milk ya cunt")
        elif enemy['name'] == 'darth maul':
            print(f"{player['name']}: who?")
        else:
            print(f"{player['name']}: {player['line2']}")
        time.sleep(2.5)
        print(f"{enemy['name']}: {enemy['line2']}")
        time.sleep(2.5)
    dialog(player_stats, enemy)
 
    def run(player, enemy):
        os.system('cls')
        print(f"{player['name']}: {player['running line']}")
        time.sleep(2)
        print(f"{enemy['name']}: {enemy['running line']}")
        time.sleep(4)

    def shopping():
        os.system('cls')
        print('3 items from the shop: ')
        for i in range(3):
            time.sleep(1.5)
            if i != 0:
                print(', ', end = '')
            print(random.choices(shop_items, weights=[4, 4]+[ 1 for _ in range(13)], k=1)[0]['name'], end='', flush= True)

        time.sleep(2.5)
        print()
        new_items = (input('enter what you want to take(seperated by space, if nothing just hit enter): ').casefold()).split(' ')

        for j in new_items:
            for i in range(len(shop_items)):
                if shop_items[i]['name'] == j:
                    for k in range(len(inventory)):
                        if inventory[k]['type'] == shop_items[i]['type']:
                            del inventory[k]
                            break
                    if shop_items[i]['price'] <= player_stats['gold']:
                        player_stats['gold'] -= shop_items[i]['price']
                        print(f'congradulations you just purchased {shop_items[i]['name']}!, your new balance: {player_stats['gold']}')
                        if shop_items[i]['type'] == 'weapon':
                            player_stats['attack'] = shop_items[i]['value']
                        elif shop_items[i]['type'] == 'defense' or shop_items[i]['type'] == 'helmet' or shop_items[i]['type'] == 'cloth':
                            player_stats['defense'] = shop_items[i]['value']
                        inventory.append(shop_items[i])
                    else:
                        print(f'you don\'t have enough coins! for {shop_items[i]['name']}')

    while True:
        while (move := input('choose your move(attack(a), use item(u), run(r)): ').casefold()) not in ('a', 'u', 'r'):
            print('error try again!')
        if move == 'a':
            print('your turn*')
            enemy['defense'] -= player_stats['attack']
            remaining_attack = enemy['defense']
            if remaining_attack < 0:
                enemy['health'] = enemy['health'] - abs(remaining_attack)
            if enemy['defense'] < 0:
                enemy['defense'] = 0
            if enemy['health'] <= 0:
                time.sleep(2.5)
                print(f"{enemy['name']} has been slain")
                defeated_enemies.append(enemy['name'])
                for i in range(len(enemies)):
                    if enemies[i]['name'] == enemy['name']:
                        del enemies[i]
                        break
                time.sleep(2.5)
                if len(enemies) == 0:
                    break    
                player_stats['gold'] += enemy['gold']
                print(f"your enemies gold was transferred to you, your current balance: {player_stats['gold']}")
                time.sleep(2.5)
                print(f'{enemy['name']}s inventory: {[i['name'] for i in enemy['inventory']]}')
                time.sleep(2.5)
                new_items = (input('enter what you want to take(seperated by space, press enter if nothing): ').casefold()).split(' ')
                indexes = []
                items_to_append = []
                for j in new_items:
                    for i in range(len(enemy['inventory'])):
                        if enemy['inventory'][i]['name'] == j:
                            for k in range(len(inventory)):
                                if inventory[k]['type'] == enemy['inventory'][i]['type']:
                                    indexes.append(k)
                            items_to_append.append(enemy['inventory'][i])
                for i in sorted(indexes, reverse= True):
                    del inventory[i]
                for i in items_to_append:
                    inventory.append(i)
                while (go_shop := input('do you want to go to shop?(y/n): ').casefold()) not in ('n', 'y'):
                    print('error try again')
                if go_shop == 'y':
                    shopping()
                break
            else:
                time.sleep(2)
                print(f'you dealt {player_stats['attack']} damage, {enemy['name']} health now: {enemy['health']}, {enemy['name']} defense now: {enemy['defense']}')
                time.sleep(2)
            print(f'{enemy["name"]}s turn*')
            player_stats['defense'] -= enemy['attack']
            remaining_attack = player_stats['defense']
            if remaining_attack < 0:
                player_stats['health'] = player_stats['health'] - abs(remaining_attack)
            if player_stats['defense'] < 0:
                player_stats['defense'] = 0
            if player_stats['defense'] <= 0:
                for i in inventory:
                    if i['type'] == 'defense':
                        del i 
            if player_stats['health'] <= 0:
                time.sleep(2.5)
                print(f"{player_stats['name']} have been slain")
                time.sleep(2.5)
                print('game over :(')
                break
            else:
                time.sleep(2)
                print(f'{enemy['name']} dealt {enemy['attack']} damage, your health now: {player_stats['health']}, your defense now: {player_stats['defense']}')
                time.sleep(2)
            if player_stats['defense'] == 0:
                for i in range(len(inventory)):
                    if inventory[i]['type'] == 'defense':
                        del inventory[i]
                        break
            
        elif move == 'r':
            run(player_stats, enemy)
            while (go_shop := input('do you want to go to shop?(y/n): ')).casefold() not in ('n', 'y'):
                print('error try again')
            if go_shop.casefold() == 'y':
                shopping()
            break
        else:
            for i in range(len(inventory)):
                if inventory[i]['type'] == 'consumable':
                    if player_stats['health'] == 100:
                        print('your health is full')
                        time.sleep(2.5)
                        break
                    else:
                        if player_stats['health'] + inventory[i]['value'] >= 100:
                            player_stats['health'] = 100
                            print(f'you took a {inventory[i]['name']}')
                            del inventory[i]
                            time.sleep(2.5)
                            print(f"your health is now {player_stats['health']}")
                            time.sleep(2.5)
                            break
                        else:
                            player_stats['health'] += inventory[i]['value']
                            print(f'you took a {inventory[i]['name']}')
                            del inventory[i]
                            time.sleep(2.5)
                            print(f"your health is now {player_stats['health']}")
                            break
            else:
                print('you don\'t have a heal go to the shop and buy a cunsumable')

    if player_stats['health'] <= 0:
        break

    if len(enemies) == 0:
        os.system('cls')
        print()
        print()
        print("congradulations all enemies are dead, you won!".center(60))
        print()
        print()
        time.sleep(2.5)
        break

    while (con := input('continue playing or exit the game?(c/q): ')).casefold() not in ('c', 'q'):
        print('error try again')
    if con.casefold() == 'q':
        break

os.system('cls')
print('enemies you have defeated: ')
time.sleep(2)
for i in defeated_enemies:
    print(i)
    time.sleep(2)

