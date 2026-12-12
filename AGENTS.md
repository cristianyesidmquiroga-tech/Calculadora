# Reglas del repositorio

Calculadora en Python con pruebas en pytest, hecha como trabajo de formación del SENA (ADSO). Tiene las cuatro operaciones básicas; dividir entre cero lanza `ValueError`.

## Comandos

- Instalar: `pip install -r requirements.txt`.
- Probar todo: `pytest -v` (el CI lo corre en cada push y PR con Python 3.12).
- Entregar: `node ~/repos/herramientas/skills/git/entregar.js "tipo: descripción" --probar "pytest -v"`.

## Reglas

- Todo en español: commits, PR, issues y mensajes de error.
- Una funcionalidad por rama y por PR, con su issue; commits `tipo: descripción`.
- Nada de force, reset --hard, amend ni rebase sobre lo publicado; se corrige con `git revert`.
- Sin atribución a herramientas de IA en commits, PRs ni archivos. `CLAUDE.md` y `.claude/` nunca se suben.
- Archivos de código de máximo 700 líneas y casi sin comentarios.
- El `.env` real no se sube.
- Se construye lo que pide la guía, con la estructura de carpetas y los nombres que enseña, sin agregar funcionalidades que la guía no pide.
- El código modelo de la guía solo sirve de referencia; nunca se copia.
- Comentarios y textos mínimos, con redacción natural.
- Cada operación nueva entra con su prueba en `tests/test_calculadora.py`, incluido el caso de error si lo tiene.

## Estructura

- `calculadora.py`: funciones `sumar`, `restar`, `multiplicar` y `dividir`.
- `tests/test_calculadora.py`: pruebas de cada operación.
- `pytest.ini`: agrega la raíz al path y busca las pruebas en `tests/`.
- `requirements.txt`: dependencias (pytest).
- `.github/workflows/pruebas.yml`: CI que instala dependencias y corre `pytest -v`.
