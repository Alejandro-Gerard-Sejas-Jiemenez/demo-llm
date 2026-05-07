# Demo LLM JSON

Demo en Python que usa `llama.cpp` con una gramatica GBNF para convertir una instruccion en lenguaje natural a un JSON valido para el backend `Serverlest_Topicos`.

## Que hace

El programa recibe una frase en ingles, llama a un modelo local con `llama-cli.exe`, fuerza la salida usando `grammar.gbnf` y valida si el JSON corresponde a una accion permitida del backend.

Ejemplo de salida esperada:

```json
{
  "module": "usuario",
  "operation": "crear",
  "method": "POST",
  "endpoint": "/usuario/crear",
  "data": {
    "nombre": "John",
    "email": "john@example.com",
    "password": "123456"
  }
}
```

## Estructura esperada

Los archivos de codigo y gramatica si se suben al repositorio:

```text
demo-llm-json/
  constants.py
  grammar.gbnf
  grammar_quadruple.txt
  llm_service.py
  main.py
  prompt_service.py
  validation_service.py
```

Estos archivos/carpetas no se suben al repositorio porque son pesados o son binarios externos:

```text
demo-llm-json/
  llama/
  models/
```

## Requisitos locales

Antes de ejecutar el demo, crea estas carpetas localmente:

```text
demo-llm-json/
  llama/
  models/
```

Luego coloca:

- `llama/llama-cli.exe` y sus `.dll` necesarios, descargados o compilados desde `llama.cpp`.
- `models/gemma-2-2b-it-Q4_K_M.gguf`, o ajusta `MODEL_PATH` en `constants.py` si usas otro modelo.

El archivo `constants.py` actualmente espera estas rutas:

```python
LLAMA_CLI_PATH = ".\\llama\\llama-cli.exe"
MODEL_PATH = ".\\models\\gemma-2-2b-it-Q4_K_M.gguf"
GRAMMAR_PATH = ".\\grammar.gbnf"
```

## Ejecucion

Desde la carpeta `demo-llm-json`:

```powershell
python main.py
```

Luego escribe una instruccion en ingles, por ejemplo:

```text
Create a user named John with email john@example.com and password 123456
```

## Nota sobre el repositorio

El `.gitignore` excluye `models/`, `llama/`, archivos `.gguf`, `.dll`, `.exe` y caches locales. Esto permite subir el proyecto sin incluir el modelo ni los binarios de `llama.cpp`.

Si otra persona clona el repositorio, debe descargar por separado el ejecutable de `llama.cpp` y el modelo compatible antes de ejecutar el demo.
