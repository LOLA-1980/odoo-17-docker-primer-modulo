# Mi Primer Módulo en Odoo 17 (Docker)

Este repositorio contiene un módulo personalizado desarrollado como práctica de aprendizaje en **Odoo 17**, utilizando un entorno con **Docker**.

El objetivo fue comprender el flujo completo de desarrollo en Odoo:
modelo → vistas → acciones → menú → base de datos → instalación del módulo.

---

## 🚀 Tecnologías usadas

- Odoo 17
- Python
- PostgreSQL
- Docker & Docker Compose
- XML (vistas, acciones y menús)

---

## 📦 Funcionalidad del módulo

El módulo **Mi Primer Módulo** permite gestionar contactos personalizados.

Funcionalidades:
- Crear contactos
- Visualizar contactos en lista (tree view)
- Crear y editar contactos en formulario (form view)
- Acceder a los contactos desde un menú propio en Odoo

Campos del contacto:
- Nombre
- Email
- Teléfono

---

## 🧱 Estructura del proyecto

odoo-mi-primer-modulo/
│
├── docker-compose.yml
├── README.md
│
└── extra-addons/
└── mi_primer_modulo/
├── manifest.py
├── init.py
├── models/
│ ├── init.py
│ └── contacto.py
└── views/
├── contacto_views.xml
├── action.xml
└── menu.xml


---

## 🧠 Pasos para crear el módulo

### 1️⃣ Crear el modelo (Python)
Se creó un modelo personalizado heredando de `models.Model`.

```python
from odoo import models, fields

class Contacto(models.Model):
    _name = "mi_primer_modulo.contacto"
    _description = "Contacto"

    name = fields.Char(string="Nombre", required=True)
    email = fields.Char(string="Email")
    telefono = fields.Char(string="Teléfono")

## 2️⃣ Crear vistas (XML)

Se definieron las vistas necesarias para visualizar y gestionar los contactos desde la interfaz de Odoo.

- **Tree view**: para listar contactos
- **Form view**: para crear y editar contactos

Archivo:
views/contacto_views.xml


---

## 3️⃣ Crear acción

Se creó una acción de tipo `ir.actions.act_window` que permite abrir las vistas del modelo desde el menú.

Archivo:
views/action.xml


Esta acción conecta el modelo con la interfaz gráfica de Odoo.

---

## 4️⃣ Crear menú

Se definieron los menús del módulo:

- Menú principal: **Mi Primer Módulo**
- Submenú: **Contactos**

El submenú apunta a la acción creada previamente.

Archivo:
views/menu.xml


---

## 5️⃣ Registrar archivos en el manifest

Todos los archivos XML del módulo se registraron en el archivo `__manifest__.py` para que Odoo los cargue correctamente.

```python
{
    "name": "Mi primer módulo",
    "version": "17.0.1.0.0",
    "summary": "Módulo de prueba para entorno Odoo Docker",
    "author": "Lillys",
    "category": "Custom",
    "depends": ["base"],
    "data": [
        "views/contacto_views.xml",
        "views/action.xml",
        "views/menu.xml",
    ],
    "installable": True,
    "application": True,
}

##  6️⃣ Levantar Odoo con Docker
Desde la raíz del proyecto, ejecutar:
docker-compose up -d
Verificar que los contenedores estén corriendo:
docker ps

##  7️⃣ Acceder a Odoo
Abrir el navegador y acceder a:
http://localhost:8069

##  8️⃣ Crear la base de datos
Al ingresar por primera vez a Odoo, crear la base de datos con los siguientes datos:

Nombre de base de datos: odoo_dev

Email: admin@example.com

Password: admin

Idioma: Español

Demo data: opcional

Hacer clic en Create Database.

##  9️⃣ Activar modo desarrollador
Para poder ver menús técnicos y actualizar aplicaciones:

Ir a Settings

Activar Developer Mode

##  🔟 Instalar el módulo
🔟 Instalar el módulo

Ir a Apps

Hacer clic en Update Apps List

Buscar Mi Primer Módulo

Hacer clic en Activar

Al activarlo, el menú aparecerá en el lanzador de aplicaciones (los 9 puntitos).

## 🛠️ Problemas comunes y soluciones

### ❌ El módulo no aparece en Apps

**Causas posibles:**
- El módulo no está registrado correctamente en el `__manifest__.py`
- La ruta `extra-addons` no está configurada en `odoo.conf`
- No se actualizó la lista de aplicaciones

**Soluciones:**
1. Verificar que el módulo esté dentro de `extra-addons`
2. Revisar que `odoo.conf` incluya la ruta correcta:
addons_path = /mnt/extra-addons

3. Ir a **Apps → Update Apps List**
4. Reiniciar los contenedores:
```bash
docker-compose restart

## ❌ Odoo aparece "offline"

### Causas posibles
- El contenedor de Odoo no está corriendo
- Error al levantar Docker
- Problemas de conexión con la base de datos

### Soluciones

**Verificar contenedores activos**
```bash
docker ps



