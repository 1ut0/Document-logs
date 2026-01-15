# Pokémon API Logger 🐱‍👤

Proyecto simple en **Python** que consume la **PokeAPI** para obtener información de un Pokémon y registra la actividad de la aplicación utilizando el módulo `logging`.

Este proyecto es ideal como ejemplo introductorio para:

* Consumo de APIs REST
* Manejo básico de respuestas HTTP
* Uso de logs en Python
* Buenas prácticas iniciales de depuración

---

## 📂 Estructura del proyecto

```
├── app.py          # Script principal
├── pokemon.log     # Archivo de logs (se genera automáticamente)
└── README.md       # Documentación del proyecto
```

---

## 🚀 Funcionalidad

La aplicación:

1. Realiza una petición HTTP a la **PokeAPI**.
2. Busca un Pokémon por nombre.
3. Devuelve la información en formato JSON si el Pokémon existe.
4. Registra eventos importantes (info, warnings, errores) en un archivo de log.

---

## 🧠 Tecnologías utilizadas

* **Python 3**
* **Requests** (para consumo de la API)
* **Logging** (para registro de eventos)
* **PokeAPI** ([https://pokeapi.co/](https://pokeapi.co/))

---

## 📦 Requisitos

Antes de ejecutar el proyecto, asegurate de tener instalado:

* Python 3.8 o superior
* pip

Instalar dependencias:

```bash
pip install requests
```

---

## ▶️ Ejecución

Para ejecutar la aplicación:

```bash
python app.py
```

Por defecto, el script busca el Pokémon **Ditto**.

---

## 🧩 Uso de la función principal

```python
def pokedeck(pokemon):
```

### Parámetros

* `pokemon` (str): nombre del Pokémon a buscar.

### Retorno

* `dict`: información del Pokémon si existe.
* `None`: si el Pokémon no es encontrado.

---

## 📝 Logs

Los logs se guardan en el archivo `pokemon.log` con el siguiente formato:

```
NIVEL - mensaje - nombre_del_hilo - fecha_hora
```

### Niveles utilizados

* DEBUG
* INFO
* WARNING
* ERROR
* CRITICAL

Esto permite un mejor seguimiento del comportamiento de la aplicación.

---

## ⚠️ Manejo de errores

* Si el Pokémon no existe, se registra un `WARNING`.
* La aplicación no se detiene ante respuestas inesperadas.

---

## 📌 Posibles mejoras

* Manejo de excepciones (`try/except`)
* Mostrar datos específicos del Pokémon (nombre, tipos, habilidades)
* Agregar argumentos por consola
* Tests unitarios
* Interfaz CLI o web

---

## 👨‍💻 Autor

**Luciano Gutiérrez**

Proyecto educativo para prácticas de Python y APIs REST.

---

## 📄 Licencia

Este proyecto es de uso libre con fines educativos.
