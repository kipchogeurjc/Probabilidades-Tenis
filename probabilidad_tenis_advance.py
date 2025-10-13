import random

NUM_SIMULATIONS = 10000
PLAYER_PROBABILITY_DECISIVE = 0.8  # Probabilidad en puntos decisivos

# Contador de puntos totales por partido [player1, player2]
total_points = [0, 0]


def simulate_point(is_decisive=False):
    """Simula un punto; si is_decisive usa PLAYER_PROBABILITY_DECISIVE."""
    global total_points
    prob = PLAYER_PROBABILITY_DECISIVE if is_decisive else PLAYER_PROBABILITY_COMMON
    if prob > random.random():
        total_points[0] += 1
        return 'Player 1'
    else:
        total_points[1] += 1
        return 'Player 2'

# --- TENIS ---
def simulate_game_tennis():
    score = [0, 0]
    while True:
        # Punto decisivo: si la suma de 1 punto a cualquiera de los jugadores
        # haría que ese jugador ganara el juego inmediatamente
        is_decisive = False
        if (score[0] + 1 >= 4 and abs((score[0] + 1) - score[1]) >= 2) or \
           (score[1] + 1 >= 4 and abs((score[1] + 1) - score[0]) >= 2):
            is_decisive = True

        winner = simulate_point(is_decisive)
        if winner == 'Player 1':
            score[0] += 1
        else:
            score[1] += 1
        if (score[0] >= 4 or score[1] >= 4) and abs(score[0] - score[1]) >= 2:
            return 'Player 1' if score[0] > score[1] else 'Player 2'

def simulate_tiebreak_tennis():
    points = [0, 0]
    while True:
        # Punto decisivo en tiebreak: si sumando 1 punto a alguno se gana el tiebreak
        is_decisive = False
        if (points[0] + 1 >= 7 and abs((points[0] + 1) - points[1]) >= 2) or \
           (points[1] + 1 >= 7 and abs((points[1] + 1) - points[0]) >= 2):
            is_decisive = True

        winner = simulate_point(is_decisive)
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
        # Punto decisivo: si sumando 1 a alguno se ganaría el set (21 con diff>=2)
        is_decisive = False
        if (points[0] + 1 >= 21 and abs((points[0] + 1) - points[1]) >= 2) or \
           (points[1] + 1 >= 21 and abs((points[1] + 1) - points[0]) >= 2):
            is_decisive = True

        winner = simulate_point(is_decisive)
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
        # Punto decisivo: si sumando 1 a alguno se ganaría el set (11 con diff>=2)
        is_decisive = False
        if (points[0] + 1 >= 11 and abs((points[0] + 1) - points[1]) >= 2) or \
           (points[1] + 1 >= 11 and abs((points[1] + 1) - points[0]) >= 2):
            is_decisive = True

        winner = simulate_point(is_decisive)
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
    global PLAYER_PROBABILITY_COMMON, total_points
    probs = []
    win_tennis = []
    win_badminton = []
    win_pingpong = []
    paradox_tennis = []
    paradox_badminton = []
    paradox_pingpong = []
    # Guardar cuentas brutas por probabilidad (no %)
    paradox_tennis_counts = []
    paradox_badminton_counts = []
    paradox_pingpong_counts = []
    # Acumuladores para calcular la media de la paradoja en todo el barrido
    tennis_paradox_total = 0
    badminton_paradox_total = 0
    pingpong_paradox_total = 0

    for i in range(21):  # 0.40, 0.41, ..., 0.60
        prob = round(0.4 + 0.01 * i, 2)
        PLAYER_PROBABILITY_COMMON = prob

        tennis_wins = 0
        badminton_wins = 0
        pingpong_wins = 0
        tennis_paradox = 0
        badminton_paradox = 0
        pingpong_paradox = 0

        # TENIS
        for _ in range(NUM_SIMULATIONS):
            total_points = [0, 0]
            winner = simulate_match_tennis()
            if winner == 'Player 1':
                tennis_wins += 1
                if total_points[0] < total_points[1]:
                    tennis_paradox += 1
            else:
                if total_points[0] > total_points[1]:
                    tennis_paradox += 1

        # BADMINTON
        for _ in range(NUM_SIMULATIONS):
            total_points = [0, 0]
            winner = simulate_match_badminton()
            if winner == 'Player 1':
                badminton_wins += 1
                if total_points[0] < total_points[1]:
                    badminton_paradox += 1
            else:
                if total_points[0] > total_points[1]:
                    badminton_paradox += 1

        # PING PONG
        for _ in range(NUM_SIMULATIONS):
            total_points = [0, 0]
            winner = simulate_match_pingpong()
            if winner == 'Player 1':
                pingpong_wins += 1
                if total_points[0] < total_points[1]:
                    pingpong_paradox += 1
            else:
                if total_points[0] > total_points[1]:
                    pingpong_paradox += 1

        probs.append(prob)
        win_tennis.append(100 * tennis_wins / NUM_SIMULATIONS)
        win_badminton.append(100 * badminton_wins / NUM_SIMULATIONS)
        win_pingpong.append(100 * pingpong_wins / NUM_SIMULATIONS)
        paradox_tennis.append(100 * tennis_paradox / NUM_SIMULATIONS)
        paradox_badminton.append(100 * badminton_paradox / NUM_SIMULATIONS)
        paradox_pingpong.append(100 * pingpong_paradox / NUM_SIMULATIONS)
        paradox_tennis_counts.append(tennis_paradox)
        paradox_badminton_counts.append(badminton_paradox)
        paradox_pingpong_counts.append(pingpong_paradox)

        # Actualizar acumuladores (contando partidos, no porcentajes)
        tennis_paradox_total += tennis_paradox
        badminton_paradox_total += badminton_paradox
        pingpong_paradox_total += pingpong_paradox

        print(f"{prob:.2f} | Tenis: {win_tennis[-1]:.2f}% (Paradoja: {paradox_tennis[-1]:.2f}%) | "
              f"Badminton: {win_badminton[-1]:.2f}% (Paradoja: {paradox_badminton[-1]:.2f}%) | "
              f"Ping Pong: {win_pingpong[-1]:.2f}% (Paradoja: {paradox_pingpong[-1]:.2f}%)")

    # Estadísticas globales: media (%) de partidos paradójicos a lo largo del barrido
    n_probs = len(probs)
    total_matches = NUM_SIMULATIONS * n_probs
    tennis_paradox_mean = 100 * tennis_paradox_total / total_matches
    badminton_paradox_mean = 100 * badminton_paradox_total / total_matches
    pingpong_paradox_mean = 100 * pingpong_paradox_total / total_matches

    print('\n----- Estadísticas globales de la paradoja -----')
    print(f'Tenis: {tennis_paradox_total} partidos paradójicos de {total_matches} -> {tennis_paradox_mean:.3f}%')
    print(f'Bádminton: {badminton_paradox_total} partidos paradójicos de {total_matches} -> {badminton_paradox_mean:.3f}%')
    print(f'Ping Pong: {pingpong_paradox_total} partidos paradójicos de {total_matches} -> {pingpong_paradox_mean:.3f}%')

    # Calcular la probabilidad media (ponderada por número de partidos paradójicos)
    def weighted_mean_prob(probs_list, counts_list, total_count):
        if total_count == 0:
            return None
        return sum(p * c for p, c in zip(probs_list, counts_list)) / total_count

    tennis_mean_prob = weighted_mean_prob(probs, paradox_tennis_counts, tennis_paradox_total)
    badminton_mean_prob = weighted_mean_prob(probs, paradox_badminton_counts, badminton_paradox_total)
    pingpong_mean_prob = weighted_mean_prob(probs, paradox_pingpong_counts, pingpong_paradox_total)

    print('\nProbabilidad media (ponderada) en la que ocurre la paradoja:')
    if tennis_mean_prob is not None:
        print(f'  Tenis: {tennis_mean_prob:.3f}')
    else:
        print('  Tenis: -- (no ocurrieron partidos paradójicos)')
    if badminton_mean_prob is not None:
        print(f'  Bádminton: {badminton_mean_prob:.3f}')
    else:
        print('  Bádminton: --')
    if pingpong_mean_prob is not None:
        print(f'  Ping Pong: {pingpong_mean_prob:.3f}')
    else:
        print('  Ping Pong: --')

    # (Se eliminaron las rutinas de graficado: este script solo imprime resultados.)


if __name__ == '__main__':
    main()