import face_recognition
import cv2
import numpy as np
import csv
import os
from datetime import datetime

# coger el input de la camara, cogemos la de por defecto (0)
video_capture = cv2.VideoCapture(0)
# cargamos las imagenes y encodificaciones de cada uno ( lo podemos automatizar con un for y os)
bradpitt_image = face_recognition.load_image_file("fotos/bradpitt.jpg") # carga la foto como un array de pixeles
bradpitt_encoding = face_recognition.face_encodings(bradpitt_image)[0] #convierte la cara en un array de numeros (128) que representa las caracteristicas de la cara, se coge el [0] porque face_recognition.face_encodings devuelve una lista de encodings, pero como solo hay una cara en la imagen, cogemos el primer elemento de la lista.
leonardo_image = face_recognition.load_image_file("fotos/leonardo.jpg")
leonardo_encoding = face_recognition.face_encodings(leonardo_image)[0]
george_image = face_recognition.load_image_file("fotos/george.jpg")
george_encoding = face_recognition.face_encodings(george_image)[0]

#lista de encodings
known_face_encoding = [
    bradpitt_encoding,
    leonardo_encoding,
    george_encoding
]
#lista de nombres
known_face_names = [
    "Brad Pitt",
    "Leonardo DiCaprio",
    "George Clooney"
    ]
# hacemos una copia para modificar luego sobre ella
known_faces_names = known_face_names.copy()

face_locations = [] # donde estan las caras en el frame
face_encodings = [] # encodings de las caras detectadas en el frame
face_names = [] # nombres de las caras detectadas en el frame
s=True # para activar o desactivar el procesamiento

now = datetime.now()
current_date = now.strftime("%d-%m-%Y")
# creacion del fichero con la fecha
with open(current_date + ".csv", "a", newline='') as f:
    writer = csv.writer(f)

    while True:
        ret, frame = video_capture.read() # lee un frame de la cara
        if not ret:
            break
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25) # reduce el frame un 25% para hacerlo mas rapido
        rgb_small_frame = np.ascontiguousarray(small_frame[:, :, ::-1]) # Asegura que el array sea contiguo en memoria para dlib
        if s:
            face_locations = face_recognition.face_locations(rgb_small_frame) # detecta donde estan las caras en el frame ( devuelve coordenadas)
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations) # genera los 128 numeros de cada cara, usando la ubicacion previa
            face_names = []
            # iteracion sobre cada cara detectada en el frame
            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(known_face_encoding, face_encoding) # compara la cara con la de la bd (True/False)
                name = ""
                face_distances = face_recognition.face_distance(known_face_encoding, face_encoding) # calcula la distancia matematica entre la cara detectada y la conocida
                best_match_index = np.argmin(face_distances) # devuelve la mas parecida, la que menos distancia tiene
                # si hay match, asigna el nombre a la cara detectada
                if matches[best_match_index]:
                    name = known_faces_names[best_match_index]
                face_names.append(name)
                # registra a la persona, la elimina de pendientes y escribe su nombre y hora
                if name in known_faces_names:
                    known_faces_names.remove(name)
                    print(known_faces_names)
                    current_time = datetime.now().strftime("%H:%M:%S")
                    writer.writerow([name, current_time])
        # muestra ek frame en una ventana, q para salir
        cv2.imshow("Attendance system", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
# libera la camara y cierra las ventanas (el archivo se cierra solo por el bloque 'with')
video_capture.release()
cv2.destroyAllWindows()
