memes = {
    "STALKEAR": "investigar a vida de alguém online",
    "CRINGE": "algo vergonhoso ou constrangedor",
    "VDD": "abreviação da palavra verdade",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "HATER": "pessoa que está constantemente criticando os outros",
    "VLW": "abreviação da palavra valeu",
    "MITAR": "arrasar ou mandar muito bem",
    "FLOPAR": "fracassar ou não fazer sucesso",
    "HITAR": "fazer muito sucesso",
    "SHIPPAR": "torcer para duas pessoas ficarem juntas",
    "GADO": "pessoa que faz tudo por alguém que gosta",
    "NPC": "pessoa que parece agir sem personalidade própria",
    "CRUSH": "pessoa por quem você está interessado",
    "DEU RUIM": "algo deu errado",
    "DEU BOM": "algo deu certo",
    "PARTIU": "vamos / bora",
    "POV": "ponto de vista",
    "FY": "For You (para você, usado no TikTok)",
    "VIRALIZAR": "se espalhar rapidamente na internet",
    "CANCELADO": "quando alguém é criticado massivamente na internet",
    "EXPOSED": "quando algo é revelado publicamente",
    "DM": "mensagem privada (Direct Message)",
    "PRINT": "captura de tela",
    "É SOBRE ISSO": "é exatamente isso / concordo totalmente",
    "METEU ESSA": "falou algo absurdo ou inesperado",
    "INTANKÁVEL": "algo tão absurdo que não dá pra aguentar",
    "AMASSOU": "foi muito bem / dominou", 
    "DO NADA": "algo inesperado",
    "TÁ PAGO": "já compensou / valeu a pena",
    "ESQUECE": "não tem mais jeito",
    "NERFAR": "diminuir a força de algo no jogo",
    "BUFAR": "aumentar a força de algo",
    "RUSHAR": "ir rápido / atacar sem pensar muito",
    "NOOB": "iniciante ruim",
    "PRO": "jogador muito bom",
    "TRYHARD": "quem se esforça demais pra ganhar",
    "GG": "good game (fim de jogo / foi bom)",
    "AFK": "away from keyboard (ausente)"
}

palavra = input("Digite uma gíria em letra maiuscula!: ")

if palavra in memes:
    print("Significado:", memes[palavra])
else:
    print("Essa gíria ainda não está no sistema")
