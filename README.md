# Sistema de Reconocimiento Facial - Control de Asistencia

Un sistema de reconocimiento facial en tiempo real que detecta y registra automáticamente la presencia de personas mediante análisis biométrico de caras.

## 📋 Descripción del Proyecto

Este proyecto implementa un sistema de control de asistencia automatizado basado en reconocimiento facial. El programa utiliza la cámara web para capturar video en tiempo real, detecta caras, las compara con una base de datos de rostros conocidos y registra automáticamente la asistencia con timestamp en un archivo CSV.

**Características principales:**
- Detección de caras en tiempo real usando modelos de deep learning
- Comparación inteligente de rostros contra base de datos conocida
- Registro automático de asistencia con hora exacta
- Generación de registros en CSV con fecha del día
- Interfaz visual con visualización en vivo del proceso
- Optimización de rendimiento mediante redimensionamiento de frames

## 🎯 Funcionalidad

El programa realiza las siguientes operaciones:

1. **Captura de video**: Accede a la cámara web del dispositivo
2. **Detección de caras**: Identifica rostros en cada frame del video
3. **Codificación facial**: Extrae características biométricas (128 puntos de referencia) de cada cara detectada
4. **Comparación**: Compara los rostros detectados con la base de datos de personas conocidas
5. **Registro**: Escribe automáticamente el nombre de la persona y la hora en un archivo CSV
6. **Visualización**: Muestra el video en tiempo real con las caras detectadas

## 🛠️ Requisitos Previos

### Sistema
- Windows 10 o superior
- Cámara web integrada o externa
- Python 3.9 o superior

### Dependencias
- `face_recognition`: Librería de reconocimiento facial
- `opencv-python` (cv2): Procesamiento de imágenes y video
- `numpy`: Operaciones numéricas
- `dlib`: Engine de machine learning (incluido en requirements)

## 📦 Instalación

### 1. Clonar o descargar el proyecto
```bash
git clone [repositorio-url]
cd reconocimientoFacialPython
```

### 2. Crear entorno virtual (opcional pero recomendado)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

**Nota especial para Windows**: El archivo `requirements.txt` incluye una rueda precompilada de dlib para Windows, que facilita la instalación sin necesidad de compiladores.

## 📁 Estructura del Proyecto

```
reconocimientoFacialPython/
├── program.py              # Archivo principal del programa
├── requirements.txt        # Dependencias del proyecto
├── README.md              # Este archivo
├── DD-MM-YYYY.csv         # Registros de asistencia (generados dinámicamente)
└── fotos/                 # Directorio con fotos de referencia
    ├── bradpitt.jpg
    ├── george.jpg
    └── leonardo.jpg
```

## 🚀 Uso

### Ejecutar el programa
```bash
python program.py
```

El programa iniciará:
1. Accederá a la cámara web
2. Mostrará una ventana con el video en tiempo real
3. Detectará caras automáticamente
4. Registrará la presencia en un archivo `.csv` con la fecha actual

### Detener el programa
Presiona la tecla **`q`** para salir de la aplicación

## 📊 Formato del Registro de Asistencia

Los registros se guardan en archivos CSV con el nombre del día (ej: `28-04-2026.csv`):

| Nombre | Hora |
|--------|------|
| Brad Pitt | 14:32:15 |
| Leonardo DiCaprio | 14:32:45 |
| George Clooney | 14:33:22 |

Cada persona se registra **solo una vez por sesión**, incluso si aparece múltiples veces en cámara.

## 🔧 Configuración Personalizada

Para añadir nuevas personas a reconocer:

1. **Agregar foto de referencia**: Coloca una imagen clara del rostro en la carpeta `fotos/`
2. **Cargar imagen y crear encoding**: Modifica `program.py` siguiendo este patrón:
```python
# Cargar imagen
nombre_image = face_recognition.load_image_file("fotos/nombre.jpg")
nombre_encoding = face_recognition.face_encodings(nombre_image)[0]

# Agregar a lista de encodings
known_face_encoding.append(nombre_encoding)

# Agregar nombre a lista
known_face_names.append("Nombre Completo")
```

## 📈 Optimizaciones Implementadas

- **Redimensionamiento de frames**: Los frames se reducen al 25% para mejorar velocidad de procesamiento
- **Aseguración de memoria contigua**: Se optimiza el acceso a datos con `np.ascontiguousarray()`
- **Procesamiento selectivo**: El análisis de caras solo se realiza cuando está habilitado

## ⚙️ Algoritmo Técnico

1. **Detección facial**: Utiliza modelos basados en HOG (Histograms of Oriented Gradients)
2. **Codificación**: Genera 128 características biométricas por rostro usando deep learning
3. **Comparación**: Calcula distancia euclidiana entre encodings para determinar similitud
4. **Umbral de decisión**: Solo considera coincidencias con distancia por debajo del umbral predeterminado

## 🐛 Solución de Problemas

| Problema | Solución |
|----------|----------|
| "No module named 'face_recognition'" | Ejecutar `pip install -r requirements.txt` |
| Cámara no se abre | Verificar permisos de cámara y disponibilidad del dispositivo |
| No detecta caras | Mejorar iluminación, usar foto de referencia de mejor calidad |
| Rendimiento lento | Reducir resolución de cámara o aumentar el factor de reducción (0.25) |
| Error al cargar fotos | Verificar que las rutas de archivos sean correctas |

## 🔐 Consideraciones de Privacidad

- Este sistema procesa datos biométricos de rostros
- Los archivos CSV contienen registros de presencia con datos personales
- Se recomienda almacenar los archivos de forma segura
- Cumplir con regulaciones locales de privacidad (GDPR, CCPA, etc.)

## 💡 Posibles Mejoras

- [ ] Interfaz gráfica (GUI) para gestión de personas
- [ ] Base de datos en lugar de archivos CSV
- [ ] Reconocimiento de emociones
- [ ] Captura de eventos de acceso fallidos
- [ ] Dashboard web de reportes
- [ ] Autenticación de dos factores
- [ ] Exportación de reportes en diferentes formatos

## 📝 Licencia

Este proyecto está disponible para uso educativo y de desarrollo.

## 👨‍💻 Autor

Proyecto desarrollado como parte del portfolio de desarrollo.

---

**Última actualización**: Abril 2026
