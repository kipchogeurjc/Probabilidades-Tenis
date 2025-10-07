import random
import matplotlib.pyplot as plt

NUM_SIMULATIONS = 10000
PLAYER_PROBABILITY = 0.5  # Se modifica en el barrido


def simulate_point():
    return 'Player 1' if PLAYER_PROBABILITY > random.random() else 'Player 2'

# --- TENIS ---
def simulate_game_tennis():
    score = [0, 0]
    while True:
        winner = simulate_point()
        if winner == 'Player 1':
            score[0] += 1
        else:
            score[1] += 1
        if (score[0] >= 4 or score[1] >= 4) and abs(score[0] - score[1]) >= 2:
            return 'Player 1' if score[0] > score[1] else 'Player 2'

def simulate_tiebreak_tennis():
    points = [0, 0]
    while True:
        winner = simulate_point()
        if winner == 'Player 1':
            points[0] += 1
        else:
            points[1] += 1
        if (points[0] >= 7 or points[1] >= 7) and abs(points[0] - points[1]) >= 2:
            return 'Player 1' if points[0] > points[1] else 'Player 2'

def simulate_set_tennis():
    games = [0, 0]
    while True:
        winner = simulate_game_tennis()
        if winner == 'Player 1':
            games[0] += 1
        else:
            games[1] += 1
        if games[0] == 6 and games[1] == 6:
            winner = simulate_tiebreak_tennis()
            if winner == 'Player 1':
                games[0] += 1
            else:
                games[1] += 1
            break
        if (games[0] >= 6 or games[1] >= 6) and abs(games[0] - games[1]) >= 2:
            break
    return 'Player 1' if games[0] > games[1] else 'Player 2'

def simulate_match_tennis():
    sets = [0, 0]
    while sets[0] < 3 and sets[1] < 3:  # Mejor de 5 sets (gana el primero a 3)
        winner = simulate_set_tennis()
        if winner == 'Player 1':
            sets[0] += 1
        else:
            sets[1] += 1
    return 'Player 1' if sets[0] > sets[1] else 'Player 2'

# --- BADMINTON ---
def simulate_set_badminton():
    points = [0, 0]
    while True:
        winner = simulate_point()
        if winner == 'Player 1':
            points[0] += 1
        else:
            points[1] += 1
        if (points[0] >= 21 or points[1] >= 21) and abs(points[0] - points[1]) >= 2:
            return 'Player 1' if points[0] > points[1] else 'Player 2'
        # Límite de 30 puntos
        if points[0] == 30 or points[1] == 30:
            return 'Player 1' if points[0] > points[1] else 'Player 2'

def simulate_match_badminton():
    games = [0, 0]
    while games[0] < 2 and games[1] < 2:  # Mejor de 3 juegos
        winner = simulate_set_badminton()
        if winner == 'Player 1':
            games[0] += 1
        else:
            games[1] += 1
    return 'Player 1' if games[0] > games[1] else 'Player 2'

# --- PING PONG ---
def simulate_set_pingpong():
    points = [0, 0]
    while True:
        winner = simulate_point()
        if winner == 'Player 1':
            points[0] += 1
        else:
            points[1] += 1
        if (points[0] >= 11 or points[1] >= 11) and abs(points[0] - points[1]) >= 2:
            return 'Player 1' if points[0] > points[1] else 'Player 2'

def simulate_match_pingpong():
    games = [0, 0]
    while games[0] < 3 and games[1] < 3:  # Mejor de 5 juegos
        winner = simulate_set_pingpong()
        if winner == 'Player 1':
            games[0] += 1
        else:
            games[1] += 1
    return 'Player 1' if games[0] > games[1] else 'Player 2'

# --- MAIN ---
def main():
    global PLAYER_PROBABILITY
    probs = []
    win_tennis = []
    win_badminton = []
    win_pingpong = []

    for i in range(21):  # 0.40, 0.41, ..., 0.60
        prob = round(0.4 + 0.01 * i, 2)
        PLAYER_PROBABILITY = prob

        tennis_wins = sum(1 for _ in range(NUM_SIMULATIONS) if simulate_match_tennis() == 'Player 1')
        badminton_wins = sum(1 for _ in range(NUM_SIMULATIONS) if simulate_match_badminton() == 'Player 1')
        pingpong_wins = sum(1 for _ in range(NUM_SIMULATIONS) if simulate_match_pingpong() == 'Player 1')

        probs.append(prob)
        win_tennis.append(100 * tennis_wins / NUM_SIMULATIONS)
        win_badminton.append(100 * badminton_wins / NUM_SIMULATIONS)
        win_pingpong.append(100 * pingpong_wins / NUM_SIMULATIONS)

        print(f"{prob:.2f} | Tenis: {win_tennis[-1]:.2f}% | Badminton: {win_badminton[-1]:.2f}% | Ping Pong: {win_pingpong[-1]:.2f}%")

    plt.plot(probs, win_tennis, marker='o', label='Tenis')
    plt.plot(probs, win_badminton, marker='s', label='Bádminton')
    plt.plot(probs, win_pingpong, marker='^', label='Ping Pong')
    plt.xlabel('Probabilidad de ganar un punto (Jugador 1)')
    plt.ylabel('% Victorias Jugador 1')
    plt.title('Probabilidad vs % Victorias Jugador 1')
    plt.legend()
    plt.grid(True)
    plt.savefig('grafica_resultados.png')  # Guarda la imagen
    plt.show()

main()