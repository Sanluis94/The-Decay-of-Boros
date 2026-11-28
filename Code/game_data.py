texto0 = "Boros depende do equilíbrio entre suas cidades-satélites. Quando a crise da meia-vida rompe esse equilíbrio, a capital começa a ruir. Geraldo, um cavalo engenheiro químico, parte para descobrir o que está acontecendo.\n\nAprenda a se mover, pular e atirar antes de seguir para Tesla."
texto1 = "Tesla abastece Boros com energia elétrica. Agora, o fornecimento falha. Geraldo segue até a cidade e enfrenta os inimigos no caminho para descobrir por que a energia deixou de chegar à capital."
texto2 = "Em Tesla, Geraldo percebe que os rastros de energia se concentram em veias de cobre. Ele segue esse caminho para descobrir o que está desviando a energia de Boros."
texto3 = "Com a energia restabelecida, Geraldo segue para Remsey, o centro industrial de Boros. As fábricas da cidade foram tomadas por aparições. Ele precisa investigar de onde esses fantasmas vêm."
texto4 = "Geraldo descobre que algo está concentrando os gases das fábricas no centro de Remsey. Para impedir que a cidade pare de vez, ele precisa atravessar a área e chegar à fonte da concentração."

level_0= {
    'terrain': '../levels/1/level_0_terrain.csv',
    'boss': '../levels/1/level_0_boss.csv',
    'enemies': '../levels/1/level_0_enemies.csv',
    'constraints': '../levels/1/level_0_constraints.csv',
    'player': '../levels/1/level_0_player.csv',
    'torch': '../levels/1/level_0_torch.csv',
    'node_pos': (600,352),
    'unlock': 1,
    'node_graphics':'../levels/overworld/level_0/',
    'title': 'Tutorial: A crise da meia-vida',
    'level_text': texto0
    }  
level_1= {
    'terrain': '../levels/1/level_1_terrain.csv',
    'boss': '../levels/1/level_1_boss.csv',
    'enemies': '../levels/1/level_1_enemies.csv',
    'constraints': '../levels/1/level_1_constraints.csv',
    'player': '../levels/1/level_1_player.csv',
    'torch': '../levels/1/level_1_torch.csv',
    'node_pos': (780,352),
    'unlock': 2,
    'node_graphics':'../levels/overworld/level_1/',
    'title': 'Tesla: A fonte de energia',
    'level_text': texto1
    }  
level_2= {
    'terrain': '../levels/1/level_2_terrain.csv',
    'boss': '../levels/1/level_2_boss.csv',
    'enemies': '../levels/1/level_2_enemies.csv',
    'constraints': '../levels/1/level_2_constraints.csv',
    'player': '../levels/1/level_2_player.csv',
    'torch': '../levels/1/level_2_torch.csv',
    'node_pos': (600,252),
    'unlock': 3,
    'node_graphics':'../levels/overworld/level_2/',
    'title': 'Tesla: Veias de cobre',
    'level_text': texto2
    }  
level_3= {
    'terrain': '../levels/1/level_3_terrain.csv',
    'boss': '../levels/1/level_3_boss.csv',
    'enemies': '../levels/1/level_3_enemies.csv',
    'constraints': '../levels/1/level_3_constraints.csv',
    'player': '../levels/1/level_3_player.csv',
    'torch': '../levels/1/level_3_torch.csv',
    'node_pos': (265,352),
    'unlock': 4,
    'node_graphics':'../levels/overworld/level_3',
    'title': 'Remsey: As fábricas',
    'level_text': texto3
    }  

level_4= {
    'terrain': '../levels/1/level_4_terrain.csv',
    'boss': '../levels/1/level_4_boss.csv',
    'enemies': '../levels/1/level_4_enemies.csv',
    'constraints': '../levels/1/level_4_constraints.csv',
    'player': '../levels/1/level_4_player.csv',
    'torch': '../levels/1/level_4_torch.csv',
    'node_pos': (600,552),
    'unlock': 4,
    'node_graphics':'../levels/overworld/level_4',
    'title': 'Remsey: O centro da crise',
    'level_text': texto4
    }  

levels = {
    0: level_0,
    1: level_1,
    2: level_2,
    3: level_3,
    4: level_4
}