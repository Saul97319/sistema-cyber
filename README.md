Guía de Configuración - Sistema Nexus

1. Requisitos Previos

Tener instalado Python 3.10 o superior.

Conexión a internet para la descarga de dependencias.

2. Configuración del Entorno Virtual (Recomendado)

Para mantener las dependencias aisladas y evitar conflictos de versiones, ejecuta:

En Windows:

python -m venv venv
venv\Scripts\activate


En macOS/Linux:

python3 -m venv venv
source venv/bin/activate


3. Instalación de Dependencias

Con el entorno virtual activado, instala las librerías necesarias:

pip install -r requirements.txt


4. Ejecución del Servidor

Inicia el sistema ejecutando el archivo principal:

python app.py


5. Acceso al Sistema

Desde la misma computadora: Ingresa a http://localhost:3000

Desde otros dispositivos (Celular/Tablet):

Abre una terminal y escribe ipconfig.

Busca la Dirección IPv4 del adaptador de "LAN inalámbrica Wi-Fi".

Ingresa en el navegador del dispositivo: http://[TU_IP_DETECTADA]:3000

6. Notas Importantes

Firewall: Si el celular no conecta, permite el tráfico del puerto 3000 (TCP) en la configuración de Firewall de Windows.

Red: Asegúrate de que tanto la PC como el celular estén conectados a la misma red Wi-Fi.

Base de Datos: El archivo database.sqlite se crea automáticamente al primer inicio si no existe.
