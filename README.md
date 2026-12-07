# MiBolsillo - Proyecto GitHub

https://github.com/p4ulaaa/Proyecto_Git_GuerreroPaulaFlorezJhosep.git

---
## Integrantes y aportes

-Paula Guerrero: 

- Creacion del repositorio y añadir el colaborador

-  Creacion del menu desde la rama feature/registrar-gasto

- Creacion del archivo gitignore

- Creacion del archivo README

-Jhosep Florez:

- Desarrollo de la opción 2: listar los gastos registrados.

- Desarrollo de la opción 3: calcular y mostrar el total de los gastos.

- Creación de la rama feature/listar-total para trabajar de manera independiente.

- Realización de mínimo cuatro commits utilizando los prefijos solicitados (feat:, fix:, docs:, style: y refactor:).

- Realización de pruebas para verificar el funcionamiento de las opciones 2 y 3.

- Subida de la rama feature/listar-total al repositorio remoto mediante GitHub.

- Integración de los cambios de mi rama con la rama principal main.

---

## Comandos Utilizados

| Comandos | Para que sirven |
|----------|--------|
| `git config --global user.name y user.email` | Le dicen a git quien soy para que los commits que haga salgan con mi nombre y mi correo de GitHub |
| `git init` | crea el repositorio de Git en mi carpeta para que se empiece a guardar el historial |
| `git add` | prepara los archivos con camnbios para guardarlos en el siguiente commit |
| `git remote add origin <url>` | conecta mi repositorio del computador con el de GitHub |
| `git push -u origin main` | sube mi main a GitHub y la deja enlazada para despues poner git push |
| `git checkout -b feature/registrar-gasto` | crea una rama nueva, en este caso la de registrar un gasto y me pasa a ella para trabajar mi parte sin tocar la rama main |
| `git push -u origin feature/registrar-gasto` | sube mi rama GitHub |
| `git checkout main` | me cambia a la rama main |
| `git pull` | me trae a mi computador lo nuevo que hay en GitHub |
| `git merge feature/registrar-gasto` | une mi rama con main para que mi trabajo quede en la rama principal |
| `git push` | sube mis commits a GitHub |

## NOTAS

> .gitignore: le dice a Git que archivos no debe subir como `__pycache__/`
o `.env`