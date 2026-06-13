from django.shortcuts import render

# Esta es la vista que venía de ejemplo (no la borres)
def inicio(request):
    return render(request, 'saludo/inicio.html')

# ----------------------------------------------------
# 👇 ACÁ AGREGÁS TU CÓDIGO NUEVO PARA EL DESAFÍO 👇
# ----------------------------------------------------

# Definimos la función 'alumnos' que va a recibir la petición (request) del navegador
def alumnos(request):
    
    # Creamos un diccionario (contexto) para guardar los datos que queremos mostrar en la web
    contexto = {
        # Guardamos un texto simple bajo la clave 'titulo'
        'titulo': 'Módulo de Nuestro Grupo',
        
        # Guardamos una lista de strings con los nombres de los pibes del grupo
        'lista': ['Alexander', 'Ben', 'Brandon', 'Belén']
    }
    
    # Retornamos la respuesta: le decimos a Django que junte el archivo HTML con nuestros datos
    return render(request, 'saludo/alumnos.html', contexto)