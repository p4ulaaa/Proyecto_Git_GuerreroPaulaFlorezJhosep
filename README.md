# MiBolsillo - Proyecto GitHub

https://github.com/p4ulaaa/Proyecto_Git_GuerreroPaulaFlorezJhosep.git

---
## Integrantes y aportes

## Paula Guerrero: 

- Creacion del repositorio y añadir el colaborador

-  Creacion del menu desde la rama feature/registrar-gasto

- creacion del archivo .gitignore

- creacion de la opcion de registrar gasto y su validacion

- Creacion de la rama fix/validar-valor

- creacion del revert

- Creacion del archivo README

## Jhosep Florez:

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
| `git add` | prepara los archivos con cambios para guardarlos en el siguiente commit |
| `git remote add origin <url>` | conecta mi repositorio del computador con el de GitHub |
| `git push -u origin main` | sube mi main a GitHub y la deja enlazada para despues poner git push |
| `git checkout -b feature/registrar-gasto` | crea una rama nueva, en este caso la de registrar un gasto y me pasa a ella para trabajar mi parte sin tocar la rama main |
| `git push -u origin feature/registrar-gasto` | sube mi rama a GitHub |
| `git checkout main` | me cambia a la rama main |
| `git pull` | me trae a mi computador lo nuevo que hay en GitHub |
| `git merge feature/registrar-gasto` | une mi rama con main para que mi trabajo quede en la rama principal |
| `git push` | sube mis commits a GitHub |
| `git commit -m "mensaje"` | Guarda los cambios que hice con git add en el historial |
| `git branch -M main` | asegura que mi rama principal se llame main |
| `git log --oneline` | muestra la lista de commits, uno por linea |
| `git status` | muestra que archivos cambiaron y cuales estan listos para guardar |
| `git push -u origin fix/validar_valor` |sube esta rama a GitHub|


## NOTAS

> .gitignore: le dice a Git que archivos no debe subir como `__pycache__/`
o `.env`

---
## EVIDENCIAS

 `push: `

 ![Imagen git push](git_push.png)

 `clone: `

 ![alt text](clone_jhosep.jpeg)

 `merge: `

 ![alt text](<conectar_ una_ rama_ con_ otra.png>)
---
`solucion del conflicto: `

- Antes de la solucion:
     ![alt text](antes_del_conflicto.png)

- Opcion elegida:
    ![alt text](opcion_elegida.png)

    > **¿Por qué se escogio esta opcion?:** 
    porque en esta opcion se describe que es lo que hace el programa, mientras que el "JHOSEP ver." es un texto temporal y un nombre de una persona y no da a entender muy bien de que es el programa, tampoco escogimos both porque el menu quedaría con dos titulos repetidos

- Despues de la solucion:
    ![alt text](despues_del_conflicto.png)

---


> `revert: `
    ![alt text](revert_captura.png)
    el error que se simulo en revert fue en la condicion de la validacion del valor en el archivo main.py y las tres ramas se unieron a main antes de eliminarse

> Antes (la parte correcta): if numero > 0:

> Despues (el error): if numero < 0:



`Eliminacion de ramas: `

- Ramas antes de ser eliminadas: 
![alt text](ramas_antes_de_eliminar.png)

- ramas eliminadas: 
![alt text](eliminacion_ramas.png)

![alt text](eliminacion_ramass.png)

`Push de la rama features/listar-total: `

<img width="425" height="239" alt="push_rama" src="https://github.com/user-attachments/assets/bb094a22-42f4-4039-93f5-acd252ab9489" />

`Commits realizados: `

<img width="425" height="239" alt="commits_realizados" src="https://github.com/user-attachments/assets/bfb91b8f-3496-4a93-a308-847e379a988d" />

`opcion 2 - listar gastos: `

<img width="425" height="239" alt="opción2_listargastos" src="https://github.com/user-attachments/assets/f67d109b-9f56-4136-8453-d52928852dbf" />

`opción 3 - mostrar total: `

<img width="425" height="239" alt="opción3_mostrartotal" src="https://github.com/user-attachments/assets/d7e53555-0086-486c-b611-01281300dc7e" />

`merge de feature/listar-total a main: `

<img width="425" height="239" alt="merge_branch" src="https://github.com/user-attachments/assets/4c8ec6a6-a0a3-47d7-942e-7f3b34032aea" />

