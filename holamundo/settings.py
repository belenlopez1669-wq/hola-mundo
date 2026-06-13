# Copia todo el proyecto del GitHub de la escuela a tu computadora
git clone https://github.com/eest3-hurlingham/hola-mundo.git

# Te mete adentro de la carpeta que acabás de descargar
cd hola-mundo

# Crea la "burbuja" llamada venv para no romper nada en tu compu
python -m venv venv

# ACTIVA la burbuja (fundamental: vas a ver un (venv) al principio de la línea)
venv\Scripts\activate

# Descarga e instala Django adentro de tu entorno virtual aislado
pip install django

# Le ordena al gerente (manage.py) que prenda el servidor web de prueba
python manage.py runserver
