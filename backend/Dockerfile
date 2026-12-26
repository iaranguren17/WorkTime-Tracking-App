# Usa una imagen ligera con una versión fija de Python.
FROM python:3.12-slim

# Evita generar archivos .pyc dentro de la imagen.
ENV PYTHONDONTWRITEBYTECODE=1
# Hace que los logs de Python se muestren inmediatamente.
ENV PYTHONUNBUFFERED=1

# Ejecuta los comandos siguientes desde /app.
WORKDIR /app

# Copia primero solo las dependencias para aprovechar la caché de Docker.
COPY requirements.txt .
# Instala las dependencias sin guardar la caché de pip.
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código de la aplicación al contenedor.
COPY . .

# Crea un usuario sin privilegios de administrador.
RUN useradd --create-home --shell /usr/sbin/nologin app
# Ejecuta la aplicación con el usuario no root.
USER app

# Documenta el puerto en el que Gunicorn recibe conexiones.
EXPOSE 8000

# Inicia Django con Gunicorn y acepta conexiones externas al contenedor.
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
