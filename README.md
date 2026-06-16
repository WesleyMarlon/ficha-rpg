# Sistema de Ficha RPG em Python

Projeto desenvolvido para praticar Programação Orientada a Objetos.
Segundo mês aprendendo programação.

## Destaques Técnicos

| Conceito POO | Aplicação no código |
| --- | --- |
| **Template Method** | `aplicar_bonus_classe()` define hook que filhas sobrescrevem |
| **Factory Pattern** | `CLASSES[classe_str]` instancia classe dinamicamente sem `if` |
| **Encapsulamento** | `@property vida_Max` recalcula stat automaticamente |
| **Herança** | `Guerreiro(Ficha)` reutiliza 90% do código base |
| **MVC** | Model=`Ficha`, View=`__str__`, Controller=loop `while` |

## Funcionalidades

- Criação de fichas com 4 classes: Guerreiro, Ladino, Mago, Clérigo
- Sistema de atributos: FOR, VIG, AGI, DES, INT, PRE
- Stats calculados automaticamente: Vida, Mana, Sanidade, Armadura
- Sistema de dano extra por nível baseado na classe
- Interface de texto estilizada

## Conceitos de POO aplicados

| Pilar | Implementação |
| --- | --- |
| **Herança** | `class Guerreiro(Ficha)` - Classes herdam de Ficha base |
| **Encapsulamento** | `@property` - Stats recalculam automaticamente |
| **Polimorfismo** | `aplicar_bonus_classe()` - Cada classe define seus bônus |
| **Template Method** | Hook `aplicar_bonus_classe()` no `__init__` |
| **Factory Pattern** | Dicionário `CLASSES` para instanciar classe escolhida |

## Como usar

```bash
python ficha.py