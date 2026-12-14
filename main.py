import requests
headers = {"User-Agent": "Mozilla/5.0 (ChessAnalyzer/1.0)"}
response = requests.get("https://api.chess.com/pub/player/Aryan_Checks/stats", headers=headers)
data = response.json()
print(f"Rapid Record: {data['chess_rapid']['record']['win']}W - {data['chess_rapid']['record']['loss']}L")
print(f"Blitz Current VS Best: {data['chess_blitz']['last']['rating']}elo VS {data['chess_blitz']['best']['rating']}elo")
