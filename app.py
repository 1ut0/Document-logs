import logging
import requests

#DEBUG: Revision de codigo inicial = 10
#INFO: Se agrega funcionalidad para obtener datos de Pokemon API = 20
#WARNING: Verificar manejo de errores en caso de Pokemon no encontrado = 30
#ERROR: Se corrige error en la impresion de datos del Pokemon = 40
#CRITICAL: Se asegura que la aplicacion no falle ante respuestas inesperadas = 50

logging.basicConfig(level=logging.INFO,
                    format='%(levelname)s - %(message)s - %(threadName)s - %(asctime)s',
                    filename='pokemon.log',
                    filemode='a')
def pokedeck(pokemon):
    logging.debug(f"Mostrando la carta de {pokemon}")

    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon.lower()}")
    if response.status_code == 200:
        logging.info("Pokémon encontrado.")
        return response.json()
    else:
        logging.warning("Pokémon no encontrado.")
        return None

if __name__ == "__main__":
    response = pokedeck("ditto")
    logging.debug("La info del Pokemon es:")

    logging.info(response)
