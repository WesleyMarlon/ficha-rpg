import monge

class Ficha:
    """
    Um sistema de criação de ficha com atributos, stats e classes.
    """
    def __init__(self, nome = "Vazio", nv=0, forca=0, vigor=0, agilidade=0, destreza=0, intelecto=0, presenca=0):
        self.nome = nome
        self.nv = nv

        # Atributos
        self.For = forca
        self.Vig = vigor
        self.Agi = agilidade
        self.Des = destreza
        self.Int = intelecto
        self.Pre = presenca

        # Stats Base
        self.classe = "Vazio"
        self.vida_Base = 20
        self.vida_Nv = 2
        self.mana_Base = 5
        self.mana_Nv = 1
        self.sanidade_Base = 10
        self.sanidade_Nv = 2
        self.reforco = 6
        self.armadura_Max = 0
        self.armadura_Equip = 0
        self.armadura_Bonus = 0

        # Sobrescrever
        self.aplicar_bonus_classe()

    def aplicar_bonus_classe(self):
        pass

    # Stats Calculados
    @property
    def vida_Max(self):
        return self.vida_Base + (self.Vig * 5) + (self.nv * (self.vida_Nv + self.Vig + self.For//2))
    
    @property
    def mana_Max(self):
        return self.mana_Base + (self.Int * 2) + (self.nv * (self.mana_Nv + self.Int//2 + self.Pre//3))

    @property
    def sanidade_Max(self):
        return self.sanidade_Base + (self.Pre * 3) + (self.nv * (self.sanidade_Nv + self.Pre//2))
    
    @property
    def armadura(self):
        bonus_Agi = self.Agi
        return self.armadura_Max + self.armadura_Equip + self.armadura_Bonus + bonus_Agi
    
    @property
    def armadura_min(self):
        return self.armadura // 5
    
    @property
    def dano_Extra(self):
        return self.nv // self.reforco
    
    @property
    def ataque_Desarmado_Max(self):
        return self.For + self.Agi + self.dano_Extra
    
    @property
    def ataque_Desarmado_Min(self):
        return self.ataque_Desarmado_Max // 5

    @property
    def ataque_Comum(self):
        return self.For + self.Agi // 2 + self.dano_Extra

    @property
    def ataque_Agil(self):
        return self.Agi + self.For // 2 + self.dano_Extra
    
    @property
    def ataque_Pesado(self):
        return self.For * 2 + self.dano_Extra
    
    @property
    def ataque_Magico(self):
        return self.Int + self.Pre // 2 + self.dano_Extra
    
    @property
    def ataque_Distancia(self):
        return self.Des + self.Agi // 2 + self.dano_Extra
    
    def equipar_armadura(self, valor):
        self.armadura_Equip += valor

    # Stats que mudam
    def desequipar_armadura(self, valor):
        self.armadura_Equip -= valor
        if self.armadura_Equip < 0:
            self.armadura_Equip = 0

    def upar_Nv(self):
        self.nv += 1
        return(self.nv)
    
    def __str__(self):
        ficha_txt = f"""
╔═══════════════════════════════════════════════╗
║ [{self.classe:^12}] {self.nome:<15} | Nível: {self.nv:<5} ║
╠═══════════════════════════════════════════════╣
║ FOR:{self.For} | VIG:{self.Vig} | AGI:{self.Agi} | DES:{self.Des} | INT:{self.Int} | PRE:{self.Pre} ║
╠═══════════════════════════════════════════════╣
║ Vida: {self.vida_Max} | Mana: {self.mana_Max:<1} | Sanidade: {self.sanidade_Max:<11}   ║
║ Armadura: {self.armadura_min}-{self.armadura} | ATK Desarmado: {self.ataque_Desarmado_Min}-{self.ataque_Desarmado_Max:<12} ║
╠═══════════════════════════════════════════════╣
║ Dano Extra: +{self.dano_Extra} | ATK Distância: +{self.ataque_Distancia:<12} ║
║ ATK Comum: +{self.ataque_Comum} | ATK Ágil: +{self.ataque_Agil:<18} ║
║ ATK Pesado: +{self.ataque_Pesado} | ATK Mágico: +{self.ataque_Magico:<15} ║
╚═══════════════════════════════════════════════╝
"""
        return ficha_txt

# Novas classes
class Guerreiro(Ficha):
    def __init__ (self, nome, nv=0, **kwargs):
        super().__init__(nome=nome, nv=nv, **kwargs)
    
    def aplicar_bonus_classe(self):
        self.classe = "Guerreiro"
        self.vida_Base = 40
        self.vida_Nv = 5
        self.reforco = 5
    
class Ladino(Ficha):
    def __init__ (self, nome, nv=0, **kwargs):
        super().__init__(nome=nome, nv=nv, **kwargs)
    
    def aplicar_bonus_classe(self):
        self.classe = "Ladino"
        self.vida_Base = 25
        self.vida_Nv = 3
        self.reforco = 3

class Mago(Ficha):
    def __init__ (self, nome, nv=0, **kwargs):
        super().__init__(nome=nome, nv=nv, **kwargs)
    
    def aplicar_bonus_classe(self):
        self.classe = "Mago"
        self.vida_Base = 20
        self.vida_Nv = 2
        self.mana_Base = 15
        self.mana_Nv = 3
        self.sanidade_Base = 15
        self.sanidade_Nv = 3
        self.reforco = 6

class Clerigo(Ficha):
    def __init__ (self, nome, nv=0, **kwargs):
        super().__init__(nome=nome, nv=nv, **kwargs)
    
    def aplicar_bonus_classe(self):
        self.classe = "Clérigo"
        self.vida_Base = 30
        self.vida_Nv = 4
        self.mana_Base = 10
        self.mana_Nv = 2
        self.sanidade_Base = 20
        self.sanidade_Nv = 4
        self.reforco = 6

CLASSES = {
    "guerreiro": Guerreiro,
    "ladino": Ladino,
    "mago": Mago,
    "clérigo": Clerigo,
    "clerigo": Clerigo
}

# Sistema de perguntas
monge.titulo("SISTEMA DE FICHA")
while True:
    nome = input("Nome: ").strip()

    monge.titulo("CLASSES")
    print("""[ Guerreiro ] Dano e Defesas acima da média.
[ Ladino ] Danos altos, alta letalidade.
[ Mago ] Magias de alto dano em área.
[ Clérigo ] Capacidade de usar poder divino.""")
    monge.linha(45)

    classe_str = input("Classe: ").strip().lower()
    if not nome or not classe_str:
        print("Não deixe nada em branco.")
        continue

    if classe_str not in CLASSES:
        print("Classe inválida, existe somente: Guerreiro, Ladino, Mago e Clérigo.")
        continue

    try:
        nv = int(input("Nível: "))
        forca = int(input("Força: "))
        vigor = int(input("Vigor: "))
        agilidade = int(input("Agilidade: "))
        destreza = int(input("Destreza: "))
        intelecto = int(input("Intelecto: "))
        presenca = int(input("Presença: "))
    except ValueError:
        print("Só pode números aqui.")
        continue

    atributos = [nv, forca, vigor, agilidade, destreza, intelecto, presenca]
    if any(x < 0 for x in atributos):
        print("Os atributos não podem ser menores que 0.")
        continue

    monge.linha(45)
    per = input("Essa vai ser sua ficha? [S/N]: ").strip().upper()
    if per not in ["S", "N"]:
        print("Valor inválido, tente novamente.")
        monge.linha(45)
        continue
    elif per == "S":
        monge.linha(45)
        break

ClasseEscolhida = CLASSES[classe_str]
ficha_final = ClasseEscolhida (
    nome=nome,
    nv=nv,
    forca=forca,
    vigor=vigor,
    agilidade=agilidade,
    destreza=destreza,
    intelecto=intelecto,
    presenca=presenca
)

# mostrar
monge.titulo("FICHA FINALIZADA")
print(ficha_final)