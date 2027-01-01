# Práctica PR2 — POO + Git & GitHub (Desarrollo del Problema 1)

- **Elaborado por:** Estudiante Sebastián Herrera — C.I. V-32.124.418 — Materia: Programación 2, Sección: 01.
- **Problema elegido:** Problema 1 — Contratos Digitales y Polimorfismo en 
la Flota Autónoma de La Hechicera ( Clases principales:`AgenteAutonomo`, `DronAereo`, `RoverTerrestre`).
- **Ramas y PRs elaborados por el estudiante:**
  - `feat/dron`: `AgenteAutonomo` y `DronAereo`.
  - `feat/rover-mision`: `RoverTerrestre`, `ejecutar_mision_flota` y bloque `if __name__ == "__main__":`.
- **Ejecución:**
  ```bash
  python ejercicio_1_32124418.py

#Para correr el programa, solo se debe de abrir una terminal en la carpeta del proyecto y ejecutar el archivo, `python ejercicio_1_32124418.py` para asi observar su salida por consola.#

- **Explicación del desarrollo de la practica:**

Para realizar la practica de laboratorio perteneciente a la materia de Programación 2, propuesta por el preparador Jesús Díaz, lo primero fue observar y analizar el material audiovisual aportado por el preparador, para asi tener una base teórica sobre Herencia, polimorfismo, orden de resolución de metodos (MRO),clases de datos y en especial Git y Github que es a lo que esta enfocado la practica, lo siguiente, fue preparar el equipo para comenzarla a realizar, para ello me registre en la plataforma de Github, instale Git en mi PC y configure todo lo necesario en mi cuenta para asi ya estar listo y comenzar a trabajar. Lo siguiente fue comenzar a desarrollar el problema 1, donde se debia desarrollar el modelo de Flota Autónoma aplicando los conceptos vistos en el material audiovisual, a través, de Python, estructurando asi las clases AgenteAutonomo, DronAereo y RoverTerrestre, junto con la lógica de misión (ejecutar_mision_flota) y una ejecución por consola protegida con if __name__ == "__main__", despues de eso lo siguiente fue crear el repositorio y comenzar a aplicar el GithubFLow, que consiste en dividir un proyecto en varias ramas, al ya tener el repositorio creado, lo vincule a Git y prepare el entorno local, despues vinculé el proyecto a GitHub (`PracticaLaboratorioPR2_git`) estableciendo el `main` como rama principal con el archivo `ejercicio_1_32124418.py` y el `README.md` inicial, luego me enfoque en las ramas:
* Rama `feat/dron` (PR #1): Se enfoco en el desarrollo del modelo (`AgenteAutonomo` y `DronAereo`), subiendo la rama al remoto, se abrió el Pull Request #1 y se fusionó en `main`.
* Rama `feat/rover-mision` (PR #2):Procedi a integrar el resto del problema (`RoverTerrestre`, `ejecutar_mision_flota` y el bloque `if __name__ == "__main__":`), abriendo el Pull Request #2 y se fusionó en `main`.
Por ultimo, se realizo una ctualización de documentación y sincronización: en `README.md` para corregir el formato Markdown y el estado de la entrega (manteniendo las ramas establecidas sin crear extras), se fusionó el cambio a `main` y se sincronizó la copia local con `git checkout main` y `git pull origin main`. 

 