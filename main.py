from enum import Enum
import random
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Jogada(Enum):
    PEDRA = 0
    PAPEL = 1
    TESOURA = 2
    
class jogada_item(BaseModel):
    jogada: Jogada

def verifica_ganhador(j1: Jogada, j2: Jogada):
    match (j1, j2):
        case _ if j1 == j2:
            return "Empate!"
        case _ if (j1.value - j2.value) % 3 == 1:
            return "Você ganhou!"
        case _ : 
            return "Computador ganhou!"
    
@app.post("/jogar")
def jogar(item: jogada_item):
    maquina = random.choice(list(Jogada))
    return {
        'resultado': verifica_ganhador(item.jogada, maquina), 
        "maquina": maquina
    }