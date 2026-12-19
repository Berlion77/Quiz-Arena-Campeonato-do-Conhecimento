"""Perguntas de exemplo, so para a demonstracao do modulo de IA (python -m ai.play).

O banco de perguntas real fica em questions/ (Eduarda Malungo).
"""


def _q(id_, area, difficulty, text, answer, wrong):
    return {"id": id_, "area": area, "difficulty": difficulty, "text": text,
            "answer": answer, "options": [answer] + wrong}


QUESTIONS = [
    # ---- historia ----
    _q(1, "history", 1, "Em que ano Angola proclamou a independência?", "1975", ["1961", "1980", "1991"]),
    _q(2, "history", 1, "Quem foi o primeiro Presidente de Angola?", "Agostinho Neto", ["José Eduardo dos Santos", "Jonas Savimbi", "Holden Roberto"]),
    _q(3, "history", 1, "Em que ano terminou a Segunda Guerra Mundial?", "1945", ["1918", "1939", "1950"]),
    _q(4, "history", 2, "Em que ano começou a luta armada de libertação de Angola (4 de Fevereiro)?", "1961", ["1956", "1966", "1975"]),
    _q(5, "history", 2, "Que rainha liderou a resistência aos portugueses nos reinos do Ndongo e Matamba?", "Njinga Mbande", ["Nefertiti", "Isabel I", "Cleópatra"]),
    _q(6, "history", 2, "Que navegador português dobrou o Cabo da Boa Esperança em 1488?", "Bartolomeu Dias", ["Vasco da Gama", "Pedro Álvares Cabral", "Diogo Cão"]),
    _q(7, "history", 3, "Em que ano foi assinado o Acordo de Alvor?", "1975", ["1974", "1976", "1973"]),
    _q(8, "history", 3, "Em que ano foi assinado o Memorando de Entendimento do Luena, que pôs fim à guerra civil?", "2002", ["1994", "1998", "2005"]),
    # ---- ciencia ----
    _q(9, "science", 1, "Qual é a fórmula química da água?", "H2O", ["CO2", "O2", "NaCl"]),
    _q(10, "science", 1, "Qual é o planeta mais próximo do Sol?", "Mercúrio", ["Vénus", "Marte", "Terra"]),
    _q(11, "science", 1, "Quantos ossos tem o corpo humano adulto?", "206", ["106", "256", "312"]),
    _q(12, "science", 2, "Que gás as plantas absorvem na fotossíntese?", "Dióxido de carbono", ["Oxigénio", "Azoto", "Hidrogénio"]),
    _q(13, "science", 2, "Qual é a velocidade aproximada da luz no vácuo?", "300 000 km/s", ["3 000 km/s", "30 000 km/s", "3 000 000 km/s"]),
    _q(14, "science", 2, "Qual é o símbolo químico do ouro?", "Au", ["Ag", "Or", "Go"]),
    _q(15, "science", 3, "Qual é o elemento mais abundante na crosta terrestre?", "Oxigénio", ["Silício", "Ferro", "Alumínio"]),
    _q(16, "science", 3, "Qual é o número atómico do carbono?", "6", ["8", "12", "14"]),
    # ---- geografia ----
    _q(17, "geography", 1, "Qual é a capital de Angola?", "Luanda", ["Benguela", "Huambo", "Lubango"]),
    _q(18, "geography", 1, "Qual é o maior oceano do mundo?", "Pacífico", ["Atlântico", "Índico", "Árctico"]),
    _q(19, "geography", 1, "Qual é a capital de Portugal?", "Lisboa", ["Porto", "Coimbra", "Faro"]),
    _q(20, "geography", 2, "Qual é o maior país de África em área?", "Argélia", ["Angola", "Egipto", "África do Sul"]),
    _q(21, "geography", 2, "Qual é a capital do Brasil?", "Brasília", ["Rio de Janeiro", "São Paulo", "Salvador"]),
    _q(22, "geography", 2, "Em que província angolana fica a cidade do Lubango?", "Huíla", ["Benguela", "Malanje", "Cuando Cubango"]),
    _q(23, "geography", 3, "Qual é o ponto mais alto de Angola?", "Morro do Moco", ["Serra da Chela", "Monte Kilimanjaro", "Pico do Cabo"]),
    _q(24, "geography", 3, "Qual é a capital da Austrália?", "Camberra", ["Sydney", "Melbourne", "Perth"]),
]
