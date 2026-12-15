# Reglas del repositorio

Calculadora en Python con pruebas en pytest, hecha como trabajo de formación del SENA (ADSO). Tiene las cuatro operaciones básicas; dividir entre cero lanza `ValueError`.

## Bases de datos (regla número uno, por encima de todas)

- Jamás se borra una base de datos: ni producción, ni staging, ni local, ni la de pruebas. Nada de `DROP DATABASE`, `DROP TABLE`, `TRUNCATE`, `DELETE` sin `WHERE`, `docker compose down -v`, `docker volume rm`, `supabase db reset`, `flyway clean`, borrar un archivo `.sqlite` ni migraciones que eliminen tablas o columnas con datos. Si una tarea parece necesitarlo, se para y se le pregunta al dueño del repo; nada más lo autoriza.
- Migraciones, datos nuevos y CRUD completo se prueban solo en una base de pruebas aparte: mismo esquema (aplicando las migraciones) y llena solo con datos inventados. Nada de datos reales, ni copias de ellos, ni datos parecidos. Si algo falla ahí, a la base original no le pasa nada.
- Las pruebas nunca se conectan a la base real: usan una base en memoria o su propia variable de conexión de pruebas, y fallan si esa variable falta.
- Antes de cualquier cambio de esquema en una base real, respaldo verificado.

## Comandos

- Instalar: `pip install -r requisitos/requirements.txt`.
- Probar todo: `pytest -v` (el CI lo corre en cada PR hacia `main` con Python 3.12).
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

- `calculadora/__init__.py`: funciones `sumar`, `restar`, `multiplicar` y `dividir`.
- `tests/test_calculadora.py`: pruebas de cada operación.
- `pyproject.toml`: configura pytest para agregar la raíz al path y buscar las pruebas en `tests/`.
- `requisitos/requirements.txt`: dependencias (pytest).
- `.github/workflows/pruebas.yml`: CI que instala dependencias y corre `pytest -v`.
