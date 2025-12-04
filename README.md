# Proyecto CRUD con Flask y SQLite

## 📌 Idea del Proyecto

Este proyecto es una aplicación web sencilla construida con **Flask**, **SQLite**, **HTML**, **CSS** y **JavaScript**, que implementa un sistema CRUD (Crear, Leer, Actualizar, Eliminar) para la gestión de tareas. Su objetivo es servir como base educativa para entender cómo se conectan las capas frontend, backend y base de datos usando buenas prácticas de desarrollo.

## 🧩 Problema a Resolver

Muchos estudiantes que inician en desarrollo web tienen dificultades para comprender:

* Cómo estructurar un proyecto real.
* Cómo conectar Python/Flask con una base de datos.
* Cómo implementar CRUD.
* Cómo organizar plantillas, archivos estáticos y módulos.

Este proyecto resuelve ese problema proporcionando un ejemplo completo, funcional y ordenado.

## 🎯 Objetivos SMART

**S** (Específico): Construir una aplicación web CRUD funcional utilizando Flask y SQLite.

**M** (Medible): La aplicación debe permitir crear, listar, editar y eliminar tareas, evidenciando su funcionamiento desde el navegador.

**A** (Alcanzable): El proyecto utiliza tecnologías accesibles para estudiantes iniciales: Python, HTML, CSS y SQLite.

**R** (Relevante): La estructura del proyecto coincide con las buenas prácticas modernas de desarrollo web.

**T** (Temporal): El proyecto puede completarse en menos de 2 horas con la guía proporcionada.

---

# 🧠 Modelo CANVAS del Proyecto

## 1. **Propuesta de Valor**

Ofrecer un ejemplo educativo completo que permita comprender cómo funciona un CRUD con Flask.

## 2. **Segmento de Clientes**

Estudiantes de programación, bootcamps, personas aprendiendo desarrollo web backend.

## 3. **Canales**

Repositorio local del estudiante, GitHub, entregas académicas.

## 4. **Relación con Clientes**

Aprendizaje autónomo guiado; el proyecto funciona como plantilla de estudio.

## 5. **Fuentes de Ingresos**

Proyecto educativo sin fines comerciales.

## 6. **Recursos Clave**

* Python 3
* Flask
* SQLite
* HTML/CSS/JS
* Estructura de carpetas basada en buenas prácticas

## 7. **Actividades Clave**

* Implementación del backend
* Integración con base de datos SQLite
* Desarrollo del frontend
* Pruebas de CRUD

## 8. **Socios Clave**

Framework Flask y ecosistema de librerías.

## 9. **Estructura de Costos**

Costo cero (herramientas gratuitas).

---

# ⚙️ Instalación y Configuración del Entorno

## 📁 1. Crear el entorno virtual

```bash
python -m venv venv
```

## ▶️ 2. Activar el entorno virtual

**Windows:**

```bash
.\venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

## 📦 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🚀 4. Ejecutar la aplicación

```bash
python app.py
```

## 🌐 5. Abrir en el navegador

```
http://127.0.0.1:5000
```

---

# 📂 Estructura del Proyecto

```
proyectoBootcamp/
│ app.py
│ models.py
│ requirements.txt
│ README.md
│
├── instance/
│      app.db -> Se va a crear automaticamente
├── templates/
│      base.html
│      index.html
└── static/
       └── css/
             styles.css
```

---

# ✔️ Notas Finales

Este proyecto sirve como base para prácticas de desarrollo backend, integración con base de datos y despliegue básico. Se puede extender fácilmente para incluir autenticación, API REST, Bootstrap, paginación o roles de usuario.
