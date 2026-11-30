# def make_order(customer, size, *toppings, **extras):
#     size_prices = {
#         "small": 10,
#         "medium": 15,
#         "large": 20,
#     }
#     topping_price = 2
#     delivery_price = 5
#
#     total = size_prices.get(size, 0) + len(toppings) * topping_price
#     if extras.get("delivery", False):
#         total += delivery_price
#
#     print(f"--- Receipt for {customer} ---")
#     print(f"Size: {size} (${size_prices.get(size, 0)})")
#
#     if toppings:
#         print("Toppings:")
#         for topping in toppings:
#             print(f"  - {topping} (${topping_price})")
#     else:
#         print("Toppings: None")
#
#     if extras:
#         print("Extras:")
#         for key, value in extras.items():
#             if key == "delivery" and value:
#                 print(f"  - delivery: {value} (+${delivery_price})")
#             else:
#                 print(f"  - {key}: {value}")
#
#     print(f"Total: ${total}")
#     print("-" * 28)
#     return total
#
#
# make_order("Nino", "large", "cheese", "olives", delivery=True, drink="Cola")
#
# toppings = ["cheese", "mushrooms", "ham"]
# extras = {"delivery": False, "note": "No onions"}
# make_order("Luka", "medium", *toppings, **extras)



# players = [
#     {"nick": "ShadowWolf", "level": 42, "wins": 120, "losses": 30},
#     {"nick": "PixelQueen", "level": 42, "wins": 95, "losses": 10},
#     {"nick": "NoobMaster", "level": 7, "wins": 3, "losses": 40},
#     {"nick": "DragonFly", "level": 58, "wins": 200, "losses": 100},
#     {"nick": "CatLord", "level": 58, "wins": 150, "losses": 25},
# ]
#
#
# leaderboard = sorted(players, key=lambda x: (x["level"], x["wins"]), reverse=True)
# print('Leaderboard:')
# for x in leaderboard:
#     print(f"  {x['nick']} - lvl {x['level']}, wins {x['wins']}")
#
# consistent = sorted(players, key=lambda x: x["wins"] / (x["wins"] + x["losses"]), reverse=True)
# print('Consistent:')
# for x in consistent:
#     winrate = x['wins'] / (x['wins'] + x['losses'])
#     print(f"  {x['nick']} - win rate: {winrate:.2%}")
#
# top = sorted([x['nick'] for x in players], key=lambda x:(len(x),x), reverse=True)
#
# print('Top Nicks:')
# for x in top:
#     print(f"  {x}")


songs = [
    {"title": "Sunrise", "artist": "Luna", "duration": 215, "plays": 5400},
    {"title": "Midnight Drive", "artist": "Neon Pulse", "duration": 187, "plays": 12800},
    {"title": "Ocean Eyes", "artist": "Luna", "duration": 243, "plays": 9100},
    {"title": "Thunder", "artist": "Neon Pulse", "duration": 201, "plays": 7600},
    {"title": "Quiet Rain", "artist": "Mira", "duration": 156, "plays": 3200},
]

# def show_playlist(name, *songs):
#     print(name)
#     num = 1
#     for song in songs:
#         print(f'{num}. {song["title"]} - {song["artist"]} ({song["duration"]}second)')
#         num += 1
#
# show_playlist("Playlist", *songs)
#
# short_playlist = sorted(songs, key=lambda song: song["duration"], reverse=True)
# print()
# show_playlist("Short_Playlist", *short_playlist)
#
# top3 = sorted(songs, key=lambda song: song["duration"], reverse=True)[:3]
# print()
# show_playlist("Top 3", *top3)