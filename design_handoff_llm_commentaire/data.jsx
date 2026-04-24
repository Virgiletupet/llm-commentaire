// Fake dataset — 5 matches Premier League 2023-24
const MATCHES = [
  {
    match_id: 1,
    date: "2023-08-11",
    stadium: "Turf Moor, Burnley",
    referee: "Craig Pawson",
    journee: "J1",
    teams: { home: "Burnley", away: "Manchester City" },
    teams_short: { home: "BUR", away: "MCI" },
    final_score: { home: 0, away: 3 },
    summary:
      "Retour brutal à la réalité pour Burnley, tout juste promu, face au champion en titre. Haaland a donné le ton dès la 36ᵉ, avant que Rodri ne scelle le sort du match après la pause. La jeune équipe de Vincent Kompany a tenu trente minutes, puis s'est délitée sous la pression possession. Pep Guardiola a vu exactement ce qu'il voulait voir : du contrôle, de la patience, trois points.",
    man_of_the_match: "Erling Haaland",
    goals: [
      { minute: 36, scorer: "E. Haaland", team: "away", assist: "K. De Bruyne", type: "open_play" },
      { minute: 73, scorer: "E. Haaland", team: "away", assist: "R. Mahrez", type: "open_play" },
      { minute: 85, scorer: "R. Rodri", team: "away", assist: null, type: "free_kick" },
    ],
    cards: [
      { minute: 29, player: "J. Cullen", team: "home", type: "yellow" },
      { minute: 61, player: "K. Walker", team: "away", type: "yellow" },
      { minute: 78, player: "A. Berge", team: "home", type: "yellow" },
    ],
    substitutions: [
      { minute: 62, team: "home", player_off: "L. Bruun Larsen", player_on: "A. Odobert" },
      { minute: 70, team: "away", player_off: "K. De Bruyne", player_on: "M. Kovačić" },
      { minute: 80, team: "home", player_off: "Z. Amdouni", player_on: "M. Rodríguez" },
    ],
    key_moments: [
      { minute: 12, description: "Première occasion franche de City, frappe de Haaland détournée en corner." },
      { minute: 36, description: "Ouverture du score après une combinaison entre De Bruyne et Haaland dans la surface." },
      { minute: 58, description: "Blessure de De Bruyne — il quitte le terrain et sera absent plusieurs mois." },
      { minute: 85, description: "Coup franc magistral de Rodri dans la lucarne, 30 mètres." },
    ],
    stats: {
      possession: { home: 34, away: 66 },
      shots: { home: 6, away: 19 },
      shots_on_target: { home: 1, away: 8 },
      corners: { home: 2, away: 9 },
      fouls: { home: 14, away: 8 },
    },
    llm_score: {
      rating: 6.2,
      justification:
        "Match à sens unique mais maîtrisé avec panache. Le triplé de buts marquants — ouverture clinique, contre éclair, coup franc spectaculaire — sauve un scénario par ailleurs prévisible.",
    },
    rule_score: {
      rating: 5.8,
      breakdown: { goals: 3, score_diff: 1, key_moments: 4, cards: 3, comebacks: 0 },
    },
  },
  {
    match_id: 2,
    date: "2023-09-03",
    stadium: "Emirates Stadium, Londres",
    referee: "Anthony Taylor",
    journee: "J4",
    teams: { home: "Arsenal", away: "Manchester United" },
    teams_short: { home: "ARS", away: "MUN" },
    final_score: { home: 3, away: 1 },
    summary:
      "Un North London-clash déguisé en choc au sommet. United a mené à la 27ᵉ par Rashford, contre le cours du jeu, avant qu'Arsenal ne renverse tout dans les vingt dernières minutes. Rice a arraché un but du gauche à la 90+6, Gabriel Jesus a enfoncé le clou dans le temps additionnel. Mikel Arteta a hurlé chaque action. Old Trafford a tremblé à distance.",
    man_of_the_match: "Declan Rice",
    goals: [
      { minute: 27, scorer: "M. Rashford", team: "away", assist: "B. Fernandes", type: "open_play" },
      { minute: 69, scorer: "M. Ødegaard", team: "home", assist: "B. Saka", type: "open_play" },
      { minute: 96, scorer: "D. Rice", team: "home", assist: null, type: "open_play" },
      { minute: 101, scorer: "G. Jesus", team: "home", assist: "L. Trossard", type: "open_play" },
    ],
    cards: [
      { minute: 45, player: "B. Fernandes", team: "away", type: "yellow" },
      { minute: 67, player: "D. Rice", team: "home", type: "yellow" },
      { minute: 89, player: "C. Eriksen", team: "away", type: "yellow" },
      { minute: 95, player: "A. Diallo", team: "away", type: "yellow" },
    ],
    substitutions: [
      { minute: 58, team: "home", player_off: "E. Nketiah", player_on: "G. Jesus" },
      { minute: 71, team: "away", player_off: "M. Mount", player_on: "S. McTominay" },
      { minute: 80, team: "home", player_off: "K. Havertz", player_on: "L. Trossard" },
      { minute: 84, team: "away", player_off: "M. Rashford", player_on: "A. Diallo" },
    ],
    key_moments: [
      { minute: 27, description: "Rashford surprend Raya d'une frappe croisée du droit, contre le cours du jeu." },
      { minute: 69, description: "Ødegaard égalise après une longue séquence de possession, frappe déviée." },
      { minute: 88, description: "Højlund seul face à Raya, le gardien sort un arrêt énorme." },
      { minute: 96, description: "Rice frappe de 25 mètres, la balle glisse sous Onana — Emirates explose." },
      { minute: 101, description: "Jesus tue le match en contre sur une relance ratée de Maguire." },
    ],
    stats: {
      possession: { home: 62, away: 38 },
      shots: { home: 22, away: 10 },
      shots_on_target: { home: 7, away: 4 },
      corners: { home: 11, away: 3 },
      fouls: { home: 9, away: 12 },
    },
    llm_score: {
      rating: 8.7,
      justification:
        "Scénario renversé dans les dix dernières minutes, frappe de rupture de Rice, intensité rare. Un des matchs de la saison — l'émotion compense largement la défense fébrile de United.",
    },
    rule_score: {
      rating: 8.1,
      breakdown: { goals: 4, score_diff: 2, key_moments: 5, cards: 4, comebacks: 3 },
    },
  },
  {
    match_id: 3,
    date: "2023-12-03",
    stadium: "Anfield, Liverpool",
    referee: "Simon Hooper",
    journee: "J14",
    teams: { home: "Liverpool", away: "Fulham" },
    teams_short: { home: "LIV", away: "FUL" },
    final_score: { home: 4, away: 3 },
    summary:
      "Un cardio-match comme Anfield sait en offrir. Fulham, pourtant relégable sur le papier, a mené deux fois avant d'être rattrapé par Salah puis dépassé par un Wataru Endō survolté. Sept buts, deux penalties, une reprise acrobatique de Robertson, et un Klopp qui a dansé sur le banc. Le temps additionnel a été un supplice pour les Cottagers.",
    man_of_the_match: "Mohamed Salah",
    goals: [
      { minute: 8, scorer: "K. Tete", team: "away", assist: "A. Iwobi", type: "open_play" },
      { minute: 19, scorer: "T. Alexander-Arnold", team: "home", assist: null, type: "free_kick" },
      { minute: 32, scorer: "A. Pereira", team: "away", assist: "W. Willian", type: "penalty" },
      { minute: 44, scorer: "M. Salah", team: "home", assist: "D. Núñez", type: "penalty" },
      { minute: 58, scorer: "A. Robertson", team: "home", assist: "M. Salah", type: "header" },
      { minute: 73, scorer: "H. Wilson", team: "away", assist: null, type: "open_play" },
      { minute: 88, scorer: "W. Endō", team: "home", assist: "M. Salah", type: "open_play" },
    ],
    cards: [
      { minute: 22, player: "A. Mac Allister", team: "home", type: "yellow" },
      { minute: 54, player: "T. Adarabioyo", team: "away", type: "yellow" },
      { minute: 69, player: "K. Tete", team: "away", type: "yellow" },
      { minute: 90, player: "B. Reid", team: "away", type: "yellow" },
    ],
    substitutions: [
      { minute: 65, team: "home", player_off: "D. Núñez", player_on: "D. Gakpo" },
      { minute: 70, team: "away", player_off: "W. Willian", player_on: "H. Wilson" },
      { minute: 82, team: "home", player_off: "D. Jota", player_on: "W. Endō" },
    ],
    key_moments: [
      { minute: 8, description: "Fulham ouvre le score dès l'entame, Anfield glacé." },
      { minute: 32, description: "Van Dijk concède un penalty discutable, Pereira le transforme." },
      { minute: 58, description: "Reprise acrobatique de Robertson sur corner, égalisation spectaculaire." },
      { minute: 73, description: "Wilson trompe Alisson d'un plat du pied, 3-3." },
      { minute: 88, description: "Endō, entré en jeu, marque son premier but en Premier League — délire à Anfield." },
    ],
    stats: {
      possession: { home: 64, away: 36 },
      shots: { home: 23, away: 11 },
      shots_on_target: { home: 11, away: 6 },
      corners: { home: 8, away: 3 },
      fouls: { home: 11, away: 13 },
    },
    llm_score: {
      rating: 9.1,
      justification:
        "Match référence de la saison : sept buts, trois retournements, premier but d'Endō en fin de rencontre. Tout ce qu'on attend d'Anfield un samedi soir.",
    },
    rule_score: {
      rating: 8.9,
      breakdown: { goals: 5, score_diff: 1, key_moments: 5, cards: 4, comebacks: 5 },
    },
  },
  {
    match_id: 4,
    date: "2023-11-12",
    stadium: "Stamford Bridge, Londres",
    referee: "Anthony Taylor",
    journee: "J12",
    teams: { home: "Chelsea", away: "Manchester City" },
    teams_short: { home: "CHE", away: "MCI" },
    final_score: { home: 4, away: 4 },
    summary:
      "Huit buts, deux equipes qui se neutralisent dans le chaos. City a mené 2-1 à la mi-temps, Chelsea a basculé 4-2 à la 37ᵉ minute de la seconde période — avant que Haaland (penalty) puis Rodri (89ᵉ) n'arrachent un nul complètement fou. Pochettino a levé les bras au ciel, Guardiola a souri comme après une défaite évitée.",
    man_of_the_match: "Raheem Sterling",
    goals: [
      { minute: 25, scorer: "T. Silva", team: "home", assist: "R. Sterling", type: "header" },
      { minute: 37, scorer: "E. Haaland", team: "away", assist: "J. Grealish", type: "open_play" },
      { minute: 45, scorer: "M. Nunes", team: "away", assist: "K. De Bruyne", type: "open_play" },
      { minute: 63, scorer: "R. Sterling", team: "home", assist: "C. Palmer", type: "open_play" },
      { minute: 67, scorer: "N. Jackson", team: "home", assist: "R. Sterling", type: "open_play" },
      { minute: 82, scorer: "E. Haaland", team: "away", assist: null, type: "penalty" },
      { minute: 87, scorer: "C. Palmer", team: "home", assist: null, type: "penalty" },
      { minute: 89, scorer: "R. Rodri", team: "away", assist: "P. Foden", type: "open_play" },
    ],
    cards: [
      { minute: 18, player: "M. Caicedo", team: "home", type: "yellow" },
      { minute: 44, player: "R. Dias", team: "away", type: "yellow" },
      { minute: 66, player: "M. Akanji", team: "away", type: "yellow" },
      { minute: 79, player: "A. Disasi", team: "home", type: "yellow" },
      { minute: 88, player: "C. Gvardiol", team: "away", type: "yellow" },
    ],
    substitutions: [
      { minute: 60, team: "away", player_off: "J. Grealish", player_on: "P. Foden" },
      { minute: 74, team: "home", player_off: "N. Jackson", player_on: "A. Broja" },
      { minute: 80, team: "away", player_off: "B. Silva", player_on: "J. Alvarez" },
    ],
    key_moments: [
      { minute: 25, description: "Thiago Silva ouvre le score de la tête sur corner de Sterling." },
      { minute: 45, description: "City double la mise juste avant la pause, Nunes de loin." },
      { minute: 67, description: "Chelsea inscrit deux buts en quatre minutes, Stamford Bridge debout." },
      { minute: 87, description: "Palmer enfoncera un penalty froid à la 87ᵉ, 4-3." },
      { minute: 89, description: "Rodri égalise deux minutes plus tard, le stade s'effondre." },
    ],
    stats: {
      possession: { home: 41, away: 59 },
      shots: { home: 14, away: 21 },
      shots_on_target: { home: 7, away: 9 },
      corners: { home: 5, away: 8 },
      fouls: { home: 13, away: 10 },
    },
    llm_score: {
      rating: 9.4,
      justification:
        "Probablement LE match de la saison. Huit buts, scénario à rebondissements, qualité technique constante. Rare concentration d'intensité sur 90 minutes.",
    },
    rule_score: {
      rating: 9.2,
      breakdown: { goals: 5, score_diff: 0, key_moments: 5, cards: 5, comebacks: 5 },
    },
  },
  {
    match_id: 5,
    date: "2024-02-10",
    stadium: "Bramall Lane, Sheffield",
    referee: "Tim Robinson",
    journee: "J24",
    teams: { home: "Sheffield United", away: "Brentford" },
    teams_short: { home: "SHU", away: "BRE" },
    final_score: { home: 0, away: 0 },
    summary:
      "Un match plat, pénible, joué sur un terrain gelé. Sheffield United, lanterne rouge, n'a cadré qu'une frappe. Brentford, privé de Toney, a beaucoup couru pour peu de chose. L'arbitre Robinson a distribué les cartons plus souvent que les commentateurs n'ont eu d'occasions à décrire. Les deux managers sont sortis sans conférence de presse prolongée.",
    man_of_the_match: "Mark Flekken",
    goals: [],
    cards: [
      { minute: 23, player: "V. Souza", team: "home", type: "yellow" },
      { minute: 41, player: "V. Janelt", team: "away", type: "yellow" },
      { minute: 56, player: "O. McBurnie", team: "home", type: "yellow" },
      { minute: 74, player: "C. Baptiste", team: "away", type: "yellow" },
      { minute: 88, player: "J. Robinson", team: "home", type: "yellow" },
    ],
    substitutions: [
      { minute: 66, team: "home", player_off: "B. Brereton Díaz", player_on: "W. Osula" },
      { minute: 72, team: "away", player_off: "Y. Wissa", player_on: "K. Schade" },
      { minute: 85, team: "home", player_off: "J. Hamer", player_on: "A. Davies" },
    ],
    key_moments: [
      { minute: 14, description: "Mbeumo envoie une frappe de 20 mètres au-dessus." },
      { minute: 62, description: "McBurnie glisse devant le but vide, occasion rare." },
      { minute: 81, description: "Flekken sort un arrêt facile sur la seule frappe cadrée du match." },
    ],
    stats: {
      possession: { home: 44, away: 56 },
      shots: { home: 6, away: 9 },
      shots_on_target: { home: 1, away: 2 },
      corners: { home: 3, away: 4 },
      fouls: { home: 15, away: 11 },
    },
    llm_score: {
      rating: 3.4,
      justification:
        "Match sans enjeu offensif, faible qualité technique, rares moments marquants. Le 0-0 est fidèle à ce qu'on a vu — un match à oublier pour les deux équipes.",
    },
    rule_score: {
      rating: 3.1,
      breakdown: { goals: 0, score_diff: 0, key_moments: 2, cards: 5, comebacks: 0 },
    },
  },
  {
    match_id: 6,
    date: "2023-10-29",
    stadium: "Old Trafford, Manchester",
    referee: "Michael Oliver",
    journee: "J10",
    teams: { home: "Manchester City", away: "Liverpool" },
    teams_short: { home: "MCI", away: "LIV" },
    final_score: { home: 2, away: 2 },
    summary:
      "Un classique qui tient ses promesses. City a frappé tôt par Haaland, Liverpool a répondu par Salah avant que Foden ne redonne l'avantage. Núñez a égalisé dans le temps additionnel d'une tête décroisée. Klopp et Guardiola se sont serré la main comme deux boxeurs en fin de round.",
    man_of_the_match: "Mohamed Salah",
    goals: [
      { minute: 27, scorer: "E. Haaland", team: "home", assist: "K. De Bruyne", type: "open_play" },
      { minute: 49, scorer: "M. Salah", team: "away", assist: "T. Alexander-Arnold", type: "open_play" },
      { minute: 77, scorer: "P. Foden", team: "home", assist: null, type: "open_play" },
      { minute: 91, scorer: "D. Núñez", team: "away", assist: "A. Robertson", type: "header" },
    ],
    cards: [
      { minute: 38, player: "J. Stones", team: "home", type: "yellow" },
      { minute: 64, player: "C. Gakpo", team: "away", type: "yellow" },
      { minute: 89, player: "R. Dias", team: "home", type: "yellow" },
    ],
    substitutions: [
      { minute: 70, team: "away", player_off: "C. Gakpo", player_on: "D. Núñez" },
      { minute: 75, team: "home", player_off: "B. Silva", player_on: "M. Kovačić" },
    ],
    key_moments: [
      { minute: 27, description: "Haaland ouvre le score, reprise de près sur centre de De Bruyne." },
      { minute: 49, description: "Salah égalise juste après la pause, frappe croisée imparable." },
      { minute: 77, description: "Foden redonne l'avantage à City d'une frappe enroulée." },
      { minute: 91, description: "Núñez surgit au deuxième poteau pour arracher le nul." },
    ],
    stats: {
      possession: { home: 54, away: 46 },
      shots: { home: 14, away: 13 },
      shots_on_target: { home: 6, away: 5 },
      corners: { home: 7, away: 5 },
      fouls: { home: 11, away: 10 },
    },
    llm_score: {
      rating: 8.3,
      justification:
        "Choc de très haut niveau, scénario vivant, égalisation à la 91ᵉ. Qualité technique constante des deux côtés.",
    },
    rule_score: { rating: 7.6, breakdown: { goals: 4, score_diff: 2, key_moments: 4, cards: 3, comebacks: 3 } },
  },
  {
    match_id: 7,
    date: "2024-01-21",
    stadium: "Emirates Stadium, Londres",
    referee: "Jarred Gillett",
    journee: "J22",
    teams: { home: "Arsenal", away: "Crystal Palace" },
    teams_short: { home: "ARS", away: "CRY" },
    final_score: { home: 5, away: 0 },
    summary:
      "Arsenal remet les pendules à l'heure. Cinq buts, une démonstration offensive portée par un Saka retrouvé (doublé) et un Martinelli virevoltant. Palace n'a jamais existé. Arteta avait besoin de ce match pour relancer son équipe dans la course au titre — c'est fait.",
    man_of_the_match: "Bukayo Saka",
    goals: [
      { minute: 11, scorer: "G. Martinelli", team: "home", assist: "B. Saka", type: "open_play" },
      { minute: 34, scorer: "B. Saka", team: "home", assist: "M. Ødegaard", type: "open_play" },
      { minute: 52, scorer: "B. Saka", team: "home", assist: null, type: "penalty" },
      { minute: 68, scorer: "K. Havertz", team: "home", assist: "J. Timber", type: "header" },
      { minute: 84, scorer: "L. Trossard", team: "home", assist: "D. Rice", type: "open_play" },
    ],
    cards: [
      { minute: 50, player: "J. Ward", team: "away", type: "yellow" },
      { minute: 77, player: "T. Mitchell", team: "away", type: "yellow" },
    ],
    substitutions: [
      { minute: 70, team: "home", player_off: "G. Martinelli", player_on: "L. Trossard" },
      { minute: 72, team: "away", player_off: "E. Eze", player_on: "O. Édouard" },
    ],
    key_moments: [
      { minute: 11, description: "Martinelli lance la soirée dès la 11ᵉ." },
      { minute: 52, description: "Saka inscrit son doublé sur penalty, Emirates en feu." },
      { minute: 84, description: "Trossard parachève un festival offensif." },
    ],
    stats: {
      possession: { home: 68, away: 32 },
      shots: { home: 24, away: 5 },
      shots_on_target: { home: 12, away: 1 },
      corners: { home: 10, away: 2 },
      fouls: { home: 7, away: 14 },
    },
    llm_score: {
      rating: 7.4,
      justification:
        "Démonstration nette et efficace. Le scénario à sens unique retire un peu de tension mais la qualité offensive est spectaculaire.",
    },
    rule_score: { rating: 6.9, breakdown: { goals: 5, score_diff: 0, key_moments: 4, cards: 2, comebacks: 0 } },
  },
  {
    match_id: 8,
    date: "2024-03-31",
    stadium: "Etihad Stadium, Manchester",
    referee: "Anthony Taylor",
    journee: "J30",
    teams: { home: "Manchester City", away: "Arsenal" },
    teams_short: { home: "MCI", away: "ARS" },
    final_score: { home: 0, away: 0 },
    summary:
      "Un duel tactique, fermé, sans buts. Arsenal est venu à l'Etihad pour ne rien concéder, et l'a fait à la perfection — Raya monumental, Saliba infranchissable. City a possédé le ballon sans jamais vraiment déstabiliser. Un 0-0 qui arrange plus Arsenal que City dans la course au titre.",
    man_of_the_match: "David Raya",
    goals: [],
    cards: [
      { minute: 33, player: "D. Rice", team: "away", type: "yellow" },
      { minute: 58, player: "R. Dias", team: "home", type: "yellow" },
      { minute: 72, player: "J. Timber", team: "away", type: "yellow" },
    ],
    substitutions: [
      { minute: 65, team: "home", player_off: "J. Alvarez", player_on: "J. Grealish" },
      { minute: 78, team: "away", player_off: "K. Havertz", player_on: "G. Jesus" },
    ],
    key_moments: [
      { minute: 28, description: "Raya détourne une frappe cadrée de De Bruyne." },
      { minute: 54, description: "Saliba contre un tir à bout portant de Haaland." },
      { minute: 81, description: "Saka part en contre mais Ederson écarte le danger." },
    ],
    stats: {
      possession: { home: 62, away: 38 },
      shots: { home: 15, away: 6 },
      shots_on_target: { home: 5, away: 2 },
      corners: { home: 9, away: 3 },
      fouls: { home: 10, away: 13 },
    },
    llm_score: {
      rating: 6.4,
      justification:
        "Match tactique de très haut niveau, zéro but mais pas d'ennui. Intensité défensive exceptionnelle, tension palpable jusqu'au coup de sifflet.",
    },
    rule_score: { rating: 4.2, breakdown: { goals: 0, score_diff: 0, key_moments: 3, cards: 3, comebacks: 0 } },
  },
  {
    match_id: 9,
    date: "2024-04-14",
    stadium: "Emirates Stadium, Londres",
    referee: "Craig Pawson",
    journee: "J33",
    teams: { home: "Arsenal", away: "Aston Villa" },
    teams_short: { home: "ARS", away: "AVL" },
    final_score: { home: 0, away: 2 },
    summary:
      "Coup de massue pour Arsenal dans la course au titre. Villa, efficace en contre, a frappé par McGinn puis Watkins en seconde période. Les Gunners ont poussé sans trouver la faille — Martínez a sorti trois arrêts décisifs. Arteta est sorti du banc abattu, le titre s'éloigne.",
    man_of_the_match: "Emiliano Martínez",
    goals: [
      { minute: 69, scorer: "J. McGinn", team: "away", assist: "L. Bailey", type: "open_play" },
      { minute: 88, scorer: "O. Watkins", team: "away", assist: "Y. Tielemans", type: "open_play" },
    ],
    cards: [
      { minute: 42, player: "D. Douglas Luiz", team: "away", type: "yellow" },
      { minute: 74, player: "W. Saliba", team: "home", type: "yellow" },
    ],
    substitutions: [
      { minute: 60, team: "home", player_off: "K. Havertz", player_on: "G. Jesus" },
      { minute: 75, team: "away", player_off: "L. Bailey", player_on: "M. Rogers" },
    ],
    key_moments: [
      { minute: 22, description: "Martínez sort un arrêt énorme sur tête de Gabriel." },
      { minute: 69, description: "McGinn ouvre le score d'une frappe lointaine." },
      { minute: 88, description: "Watkins tue le match en contre, Emirates silencieux." },
    ],
    stats: {
      possession: { home: 64, away: 36 },
      shots: { home: 19, away: 8 },
      shots_on_target: { home: 6, away: 4 },
      corners: { home: 11, away: 2 },
      fouls: { home: 9, away: 12 },
    },
    llm_score: {
      rating: 7.1,
      justification:
        "Scénario dramatique à enjeu maximal. Villa efficace, Arsenal brouillon dans le dernier geste. Pivot probable de la saison.",
    },
    rule_score: { rating: 6.5, breakdown: { goals: 2, score_diff: 2, key_moments: 4, cards: 2, comebacks: 2 } },
  },
];

window.MATCHES = MATCHES;
