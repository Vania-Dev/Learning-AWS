# ☁️ Learning AWS

[![Contributors](https://img.shields.io/github/contributors/Vania-Dev/Learning-AWS?style=for-the-badge&logo=github&label=Contributors&labelColor=101010)](https://github.com/Vania-Dev/Learning-AWS/graphs/contributors)
[![Forks](https://img.shields.io/github/forks/Vania-Dev/Learning-AWS?style=for-the-badge&logo=github&label=Forks&labelColor=101010)](https://github.com/Vania-Dev/Learning-AWS/forks)
[![Stars](https://img.shields.io/github/stars/Vania-Dev/Learning-AWS?style=for-the-badge&logo=github&labelColor=101010)](https://github.com/Vania-Dev/Learning-AWS/stargazers)
[![Issues](https://img.shields.io/github/issues/Vania-Dev/Learning-AWS?style=for-the-badge&logo=github&label=Issues&labelColor=101010)](https://github.com/Vania-Dev/Learning-AWS/issues)

<br />
<div align="center">
  <a href="https://github.com/Vania-Dev">
    <img src="images/vaniadev.png" alt="Logo" width="80" height="80">
  </a>

  <h3 align="center">Repositorio par Aprender AWS con Python 3 y boto3</h3>

  <a href="https://www.youtube.com/playlist?list=PLZLvS5NXZVytIEOJgVnbQ1MdifOoHIWyA">
    <img src="images/Learning_AWS.png" alt="Logo" style="height: 60%; width:60%;">
  </a>

  <p align="center">
    <br />
    <a href="https://github.com/Vania-Dev/Learning-AWS/issues/new?labels=bug">Reportar un Error</a>
    ·
    <a href="https://github.com/Vania-Dev/Learning-AWS/issues/new?labels=enhancement">Solicitar Mejora</a>
  </p>
</div>

---

## 📖 Introducción

Este proyecto contiene una colección de scripts en Python para interactuar con los servicios de AWS desde tu máquina local. El objetivo es aprender y experimentar con los diferentes servicios de AWS mediante ejemplos prácticos y funcionales, utilizando el SDK de AWS para Python (boto3).

## 🏗️ Cómo está creado el proyecto

El proyecto está desarrollado con Python 3.14 y utiliza [UV](https://github.com/astral-sh/uv) como gestor de paquetes y entornos virtuales. UV es una herramienta moderna y rápida que simplifica la gestión de dependencias y la ejecución de proyectos Python.

Las credenciales de AWS se gestionan mediante variables de entorno cargadas desde un archivo `.env`, garantizando la seguridad y evitando exponer información sensible en el código.

## 📁 Estructura del proyecto

```
Learning-AWS/
├── S3/                          # Scripts para Amazon S3
│   ├── all_files_in_bucket.py   # Lista archivos en un bucket
│   ├── create_bucket.py         # Crea un nuevo bucket
│   ├── delete_buckets.py        # Elimina un bucket y su contenido
│   ├── list_all_buckets.py      # Lista todos los buckets
│   ├── move_files.py            # Mueve archivos entre carpetas
│   └── upload_files.py          # Sube archivos a S3
├── files/                       # Archivos locales para pruebas
│   └── test.txt
├── .gitignore                   # Archivos ignorados por Git
├── .python-version              # Versión de Python del proyecto
├── main.py                      # Script principal
├── pyproject.toml               # Configuración del proyecto y dependencias
├── uv.lock                      # Lock file de dependencias
└── README.md                    # Este archivo
```

## 📋 Requerimientos

- Python 3.14+
- UV (gestor de paquetes)
- Cuenta de AWS con credenciales configuradas
- Dependencias:
  - `boto3` >= 1.43.12 (SDK de AWS para Python)
  - `python-dotenv` >= 1.2.2 (Gestión de variables de entorno)

## 📝 Scripts de Python

### S3 (Amazon Simple Storage Service)

- **`create_bucket.py`** - Crea un bucket de S3 en una región específica
- **`list_all_buckets.py`** - Lista todos los buckets de S3 disponibles en la cuenta
- **`upload_files.py`** - Sube archivos locales a un bucket de S3 y crea carpetas virtuales
- **`all_files_in_bucket.py`** - Lista todos los objetos dentro de un bucket con paginación
- **`move_files.py`** - Mueve archivos entre carpetas dentro del mismo bucket
- **`delete_buckets.py`** - Elimina un bucket y todo su contenido (objetos y versiones)

## 🚀 Instalación y Ejecución

### 1. 📥 Instalar UV

```bash
# En Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# En Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. 📦 Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd Learning-AWS
```

### 3. 🔐 Configurar credenciales de AWS

Crea un archivo `.env` en la raíz del proyecto con tus credenciales:

```env
AWS_ACCESS_KEY_ID=tu_access_key_id
AWS_SECRET_ACCESS_KEY=tu_secret_access_key
```

> ⚠️ **Importante**: Nunca subas el archivo `.env` a un repositorio público.

### 4. ⚙️ Instalar dependencias

```bash
uv sync
```

### 5. ▶️ Ejecutar scripts

Puedes ejecutar cualquier script usando UV:

```bash
# Listar todos los buckets
uv run python S3/list_all_buckets.py

# Crear un bucket
uv run python S3/create_bucket.py

# Subir archivos
uv run python S3/upload_files.py

# Listar archivos en un bucket
uv run python S3/all_files_in_bucket.py

# Mover archivos
uv run python S3/move_files.py

# Eliminar un bucket
uv run python S3/delete_buckets.py
```

### Ejecutar el script principal

```bash
uv run python main.py
```

## 🔧 Notas adicionales

### Configuración de credenciales alternativa

Además del archivo `.env`, puedes configurar tus credenciales de AWS usando:

1. **AWS CLI**: Ejecuta `aws configure` para configurar tus credenciales globalmente
2. **Variables de entorno del sistema**: Exporta `AWS_ACCESS_KEY_ID` y `AWS_SECRET_ACCESS_KEY`
3. **Archivo de credenciales de AWS**: `~/.aws/credentials`

### Buenas prácticas

- Siempre verifica la región de AWS antes de crear recursos
- Los nombres de buckets de S3 deben ser únicos globalmente
- Revisa los costos asociados a cada servicio de AWS antes de ejecutar scripts
- Elimina recursos que no uses para evitar cargos innecesarios

### Próximos servicios

Este proyecto está en constante desarrollo. Próximamente se agregarán scripts para:

- Amazon EC2 (Elastic Compute Cloud)
- Amazon DynamoDB
- Amazon Lambda
- Amazon SQS (Simple Queue Service)
- Amazon SNS (Simple Notification Service)

## 📚 Recursos útiles

- [Documentación de boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Documentación de AWS](https://docs.aws.amazon.com/)
- [Documentación de UV](https://github.com/astral-sh/uv)
- [AWS Free Tier](https://aws.amazon.com/free/)

---

## 📧 Contacto

[![YouTube](https://img.shields.io/badge/YouTube-vaniadev-FF0000?style=for-the-badge&logo=youtube&logoColor=white&labelColor=101010)](https://youtube.com/@VANIADEV)
[![Instagram](https://img.shields.io/badge/Instagram-@vania__dev__-E4405F?style=for-the-badge&logo=instagram&logoColor=white&labelColor=101010)](https://www.instagram.com/vania_dev_/)
[![TikTok](https://img.shields.io/badge/TikTok-@vania__dev__-69C9D0?style=for-the-badge&logo=tiktok&logoColor=white&labelColor=101010)](https://www.tiktok.com/@vania_dev_)
[![Facebook](https://img.shields.io/badge/Facebook-@vaniadev-1877F2?style=for-the-badge&logo=facebook&logoColor=white&labelColor=101010)](https://www.facebook.com/SMAEMX)
[![Link](https://img.shields.io/badge/Links-vaniadev-39E09B?style=for-the-badge&logo=Linktree&logoColor=white&labelColor=101010)](https://beacons.ai/vaniadev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ivan_Castañeda-0077B5?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=101010)](https://www.linkedin.com/in/ivan-castaneda-nazario/)
[![Web](https://img.shields.io/badge/Web-vaniadev-14a1f0?style=for-the-badge&logo=dev.to&logoColor=white&labelColor=101010)](https://vaniadev.super.site/)
[![BuyMeACoffee](https://img.shields.io/badge/Buy_Me_A_Coffee-apoya_mi_trabajo-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=white&labelColor=101010)](https://buymeacoffee.com/vania_vaniusha)

---

<div align="center">

**Hazlo con el tipo de ❤️ que deja huellas en el alma**

[⭐ Star this repo](https://github.com/Vania-Dev/Learning-AWS) • [🐛 Reportar Bug](https://github.com/Vania-Dev/Learning-AWS/issues) • [✨ Solicitar Feature](https://github.com/Vania-Dev/Learning-AWS/issues)

</div>
