# Cómo contribuir a IoT Lab

¡Gracias por querer ayudar! IoT Lab es una colección abierta de proyectos de IoT.

## Agregar un proyecto nuevo

1. Haz un fork y crea una rama desde `tony`.
2. Crea una carpeta con el nombre del proyecto en minúsculas y con guiones (`medidor-luz-ldr`).
3. Dentro pon:
   - `main.py`: el script, con `--help` y un modo `--simulate` para probarlo sin hardware.
   - `requirements.txt`: las dependencias.
   - `README.md`: qué hace, materiales, tabla de conexión de pines y cómo ejecutarlo.
4. Agrega el proyecto a la tabla del [README principal](README.md).
5. Abre un pull request hacia `tony`.

## Reglas

- **Nunca subas claves** ni contraseñas. Léelas de variables de entorno y deja un `.env.example`.
- Si el proyecto usa electricidad o agua (relés, bombas), explica los riesgos en su README.
- Textos y comentarios en español.
- Comprueba que el script compila y que `--simulate` funciona:

  ```bash
  python -m py_compile main.py
  python main.py --simulate
  ```

## Reportar un problema o proponer un proyecto

Usa los [issues](../../issues) con la plantilla que corresponda.
