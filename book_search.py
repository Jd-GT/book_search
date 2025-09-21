import re
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# Cargar la base de datos
libros_df = pd.DataFrame({
    'id_libro': range(1, 51),
    'titulo': [
        "Introducción a los Algoritmos", "El Hobbit", "Cien años de soledad", "1984", 
        "Crimen y castigo", "Orgullo y prejuicio", "Inteligencia Artificial: Un enfoque moderno", 
        "Los juegos del hambre", "El código Da Vinci", "El señor de los anillos", 
        "El principito", "Don Quijote de la Mancha", "Harry Potter y la piedra filosofal", 
        "La sombra del viento", "El alquimista", "La Odisea", "La Divina Comedia", 
        "El arte de la guerra", "Sapiens: De animales a dioses", "Homo Deus", 
        "El psicoanalista", "Rayuela", "El viejo y el mar", "It", "Carrie", 
        "Fundación", "Yo, Robot", "Neuromante", "Dune", "El retrato de Dorian Gray", 
        "Hamlet", "Macbeth", "El guardián entre el centeno", "Los miserables", 
        "La historia interminable", "Frankenstein", "El nombre de la rosa", "La tregua", 
        "El amor en los tiempos del cólera", "Ensayo sobre la ceguera", 
        "Rebelión en la granja", "Ulises", "La metamorfosis", "Metafísica", 
        "Ética a Nicómaco", "Walden", "El poder del ahora", 
        "Cómo ganar amigos e influir sobre las pers.", "Hábitos atómicos", "Deep Learning"
    ],
    'autor': [
        "Cormen", "J.R.R. Tolkien", "Gabriel García Márquez", "George Orwell", 
        "Fiódor Dostoyevski", "Jane Austen", "Russell & Norvig", "Suzanne Collins", 
        "Dan Brown", "J.R.R. Tolkien", "Antoine de Saint-Exupéry", "Miguel de Cervantes", 
        "J.K. Rowling", "Carlos Ruiz Zafón", "Paulo Coelho", "Homero", "Dante Alighieri", 
        "Sun Tzu", "Yuval Noah Harari", "Yuval Noah Harari", "John Katzenbach", 
        "Julio Cortázar", "Ernest Hemingway", "Stephen King", "Stephen King", 
        "Isaac Asimov", "Isaac Asimov", "William Gibson", "Frank Herbert", "Oscar Wilde", 
        "William Shakespeare", "William Shakespeare", "J.D. Salinger", "Victor Hugo", 
        "Michael Ende", "Mary Shelley", "Umberto Eco", "Mario Benedetti", 
        "Gabriel García Márquez", "José Saramago", "George Orwell", "James Joyce", 
        "Franz Kafka", "Aristóteles", "Aristóteles", "Henry D. Thoreau", "Eckhart Tolle", 
        "Dale Carnegie", "James Clear", "Ian Goodfellow"
    ],
    'año_publicacion': [
        2009, 1937, 1967, 1949, 1866, 1813, 2016, 2008, 2003, 1954, 1943, 1605, 1997, 
        2001, 1988, -800, 1320, -500, 2011, 2015, 2002, 1963, 1952, 1986, 1974, 1951, 
        1950, 1984, 1965, 1890, 1603, 1606, 1951, 1862, 1979, 1818, 1980, 1960, 1985, 
        1995, 1945, 1922, 1915, -350, -340, 1854, 1997, 1936, 2018, 2016
    ],
    'genero': [
        "Tecnología", "Fantasía", "Realismo mágico", "Distopía", "Clásico", 
        "Romance clásico", "Tecnología", "Distopía juvenil", "Thriller", "Fantasía épica", 
        "Filosofía infantil", "Clásico español", "Fantasía juvenil", "Misterio literario", 
        "Autoayuda/Novela", "Épica clásica", "Poesía clásica", "Filosofía/Estrategia", 
        "Historia", "Historia/Futuro", "Thriller psicológico", "Literatura vanguard.", 
        "Novela clásica", "Terror", "Terror", "Ciencia ficción", "Ciencia ficción", 
        "Ciberpunk", "Ciencia ficción", "Clásico", "Tragedia clásica", "Tragedia clásica", 
        "Literatura moderna", "Novela histórica", "Fantasía", "Ciencia ficción", 
        "Misterio histórico", "Literatura latinoam.", "Romance", "Distopía", 
        "Alegoría política", "Vanguardismo", "Existencialismo", "Filosofía", "Filosofía", 
        "Filosofía natural", "Autoayuda", "Autoayuda", "Autoayuda", "Tecnología"
    ],
    'descripcion_breve': [
        "Libro clásico de algoritmos y estructuras de datos.",
        "Viaje de Bilbo Bolsón con enanos y dragones.",
        "Saga de la familia Buendía en Macondo.",
        "Sociedad controlada por el Gran Hermano.",
        "Historia de Raskólnikov y la culpa.",
        "Elizabeth Bennet y los prejuicios sociales.",
        "Fundamentos de IA y aprendizaje automático.",
        "Katniss Everdeen lucha en la arena por sobrevivir.",
        "Misterios religiosos y simbología oculta.",
        "Viaje para destruir el Anillo Único.",
        "Reflexión sobre la vida a través de un niño viajero.",
        "Aventuras de un caballero loco y su escudero.",
        "Primer año de Harry en Hogwarts.",
        "Un niño descubre un libro maldito en Barcelona.",
        "Historia de un joven pastor en busca de su tesoro personal.",
        "Viaje de Odiseo tras la guerra de Troya.",
        "Viaje por el Infierno, Purgatorio y Paraíso.",
        "Principios estratégicos aplicados en guerra y vida.",
        "Evolución de la humanidad y su cultura.",
        "El futuro de la humanidad y la IA.",
        "Psiquiatra perseguido por un misterioso paciente.",
        "Novela abierta que rompe estructuras narrativas.",
        "Lucha de un viejo pescador con un pez enorme.",
        "Un payaso demoníaco acecha a un grupo de niños.",
        "Adolescente con poderes telequinéticos.",
        "Creación de la psicohistoria para salvar la humanidad.",
        "Relatos sobre robots y las tres leyes.",
        "Origen del ciberespacio y hackers futuristas.",
        "Lucha por el control del planeta desértico Arrakis.",
        "Un hombre que no envejece gracias a su retrato.",
        "Historia de venganza y traición en Dinamarca.",
        "Un rey dominado por la ambición y la profecía.",
        "Adolescente en crisis existencial en Nueva York.",
        "Redención de Jean Valjean en la Francia del XIX.",
        "Bastian entra en el mundo mágico de Fantasía.",
        "Científico que da vida a una criatura monstruosa.",
        "Misterios en un monasterio medieval.",
        "Diario íntimo de un hombre gris en Montevideo.",
        "Historia de un amor que dura toda la vida.",
        "Ciudad azotada por una epidemia de ceguera.",
        "Animales que se rebelan contra los humanos.",
        "Viaje interior y experimental de Leopold Bloom.",
        "Hombre que despierta convertido en insecto.",
        "Principios del ser y la realidad.",
        "Reflexiones sobre la virtud y la ética.",
        "Vida sencilla en contacto con la naturaleza.",
        "Guía para vivir en el presente.",
        "Principios para mejorar las relaciones humanas.",
        "Estrategias prácticas para cambiar hábitos.",
        "Redes neuronales profundas y aprendizaje automático."
    ]
})

# Función para reemplazar caracteres acentuados
def reemplazar_acentos(texto):
    reemplazos = {
        'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
        'à': 'a', 'è': 'e', 'ì': 'i', 'ò': 'o', 'ù': 'u',
        'ä': 'a', 'ë': 'e', 'ï': 'i', 'ö': 'o', 'ü': 'u',
        'â': 'a', 'ê': 'e', 'î': 'i', 'ô': 'o', 'û': 'u',
        'ã': 'a', 'õ': 'o', 'ñ': 'n', 'ç': 'c',
        'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U',
        'À': 'A', 'È': 'E', 'Ì': 'I', 'Ò': 'O', 'Ù': 'U',
        'Ä': 'A', 'Ë': 'E', 'Ï': 'I', 'Ö': 'O', 'Ü': 'U',
        'Â': 'A', 'Ê': 'E', 'Î': 'I', 'Ô': 'O', 'Û': 'U',
        'Ã': 'A', 'Õ': 'O', 'Ñ': 'N', 'Ç': 'C'
    }
    
    for caracter, reemplazo in reemplazos.items():
        texto = texto.replace(caracter, reemplazo)
    return texto
# Palabras de relleno a ignorar

def preprocesar_texto(texto):
    texto = reemplazar_acentos(texto.lower())
    palabras = re.findall(r'\b\w+\b', texto)
    palabras_comunes = {'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas', 
                       'de', 'en', 'y', 'o', 'a', 'del', 'al', 'con', 'por', 'para'}
    return [palabra for palabra in palabras if palabra not in palabras_comunes]

#  índices 
indice_titulo = {}
indice_descripcion = {}
indice_genero = {}
indice_autor = {}

def construir_indices():
    for _, libro in libros_df.iterrows():
        id_libro = libro['id_libro']
        
        # Índice de título
        palabras_titulo = preprocesar_texto(libro['titulo'])
        for palabra in palabras_titulo:
            if palabra not in indice_titulo:
                indice_titulo[palabra] = []
            if id_libro not in indice_titulo[palabra]:
                indice_titulo[palabra].append(id_libro)
        
        # Índice de descripcion
        palabras_descripcion = preprocesar_texto(libro['descripcion_breve'])
        for palabra in palabras_descripcion:
            if palabra not in indice_descripcion:
                indice_descripcion[palabra] = []
            if id_libro not in indice_descripcion[palabra]:
                indice_descripcion[palabra].append(id_libro)
        
        # Índice de género
        genero = preprocesar_texto(libro['genero'])
        for palabra in genero:
            if palabra not in indice_genero:
                indice_genero[palabra] = []
            if id_libro not in indice_genero[palabra]:
                indice_genero[palabra].append(id_libro)
        
        # Índice de autor
        autor = preprocesar_texto(libro['autor'])
        for palabra in autor:
            if palabra not in indice_autor:
                indice_autor[palabra] = []
            if id_libro not in indice_autor[palabra]:
                indice_autor[palabra].append(id_libro)

# Función de búsqueda difusa
def buscar_coincidencias_difusas(palabra, indice):
    coincidencias = []
    palabra = palabra.lower()
    
    for palabra_indice in indice.keys():
# Coincidencia exacta
        if palabra == palabra_indice:
            return [(palabra_indice, 3)]
        
        # Coincidencia parcial
        if palabra in palabra_indice:
            puntuacion = len(palabra) / len(palabra_indice)
            coincidencias.append((palabra_indice, puntuacion))
        
        # Coincidencia inversa
        elif palabra_indice in palabra and len(palabra_indice) > 2:
            puntuacion = len(palabra_indice) / len(palabra)
            coincidencias.append((palabra_indice, puntuacion))
    
    coincidencias.sort(key=lambda x: x[1], reverse=True)
    return coincidencias[:3]

# Función de búsqueda mejorada
def buscar_libros(palabra_clave):
    palabras_procesadas = preprocesar_texto(palabra_clave)
    if not palabras_procesadas:
        return []
    
    resultados = {}
    
    for palabra in palabras_procesadas:
        coincidencias_titulo = buscar_coincidencias_difusas(palabra, indice_titulo)
        coincidencias_descripcion = buscar_coincidencias_difusas(palabra, indice_descripcion)
        coincidencias_genero = buscar_coincidencias_difusas(palabra, indice_genero)
        coincidencias_autor = buscar_coincidencias_difusas(palabra, indice_autor)
        
        for palabra_coincidente, puntuacion_coincidencia in coincidencias_titulo:
            for id_libro in indice_titulo[palabra_coincidente]:
                if id_libro not in resultados:
                    resultados[id_libro] = 0
                resultados[id_libro] += 3 * puntuacion_coincidencia
        
        for palabra_coincidente, puntuacion_coincidencia in coincidencias_descripcion:
            for id_libro in indice_descripcion[palabra_coincidente]:
                if id_libro not in resultados:
                    resultados[id_libro] = 0
                resultados[id_libro] += 2 * puntuacion_coincidencia
        
        for palabra_coincidente, puntuacion_coincidencia in coincidencias_genero:
            for id_libro in indice_genero[palabra_coincidente]:
                if id_libro not in resultados:
                    resultados[id_libro] = 0
                resultados[id_libro] += 1 * puntuacion_coincidencia
        
        for palabra_coincidente, puntuacion_coincidencia in coincidencias_autor:
            for id_libro in indice_autor[palabra_coincidente]:
                if id_libro not in resultados:
                    resultados[id_libro] = 0
                resultados[id_libro] += 1 * puntuacion_coincidencia
    
    resultados_ordenados = sorted(
        resultados.items(),
        key=lambda x: (-x[1], -libros_df[libros_df['id_libro'] == x[0]]['año_publicacion'].values[0])
    )
    
    return resultados_ordenados

# Interfaz 
class BuscadorLibrosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Búsqueda de Libros")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Construir índices
        construir_indices()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        titulo_label = ttk.Label(main_frame, text="📚 Buscador de Libros", 
                                font=("Arial", 16, "bold"))
        titulo_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        #  de búsqueda
        ttk.Label(main_frame, text="Buscar:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.busqueda_var = tk.StringVar()
        busqueda_entry = ttk.Entry(main_frame, textvariable=self.busqueda_var, width=50)
        busqueda_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=5)
        busqueda_entry.bind('<Return>', lambda e: self.buscar())
        
        buscar_btn = ttk.Button(main_frame, text="Buscar", command=self.buscar)
        buscar_btn.grid(row=1, column=2, padx=(5, 0), pady=5)
        
# Botón de limpiar
        limpiar_btn = ttk.Button(main_frame, text="Limpiar", command=self.limpiar_resultados)
        limpiar_btn.grid(row=1, column=3, padx=(5, 0), pady=5)
        
        # Frame para resultados
        resultados_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        resultados_frame.grid(row=2, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        resultados_frame.columnconfigure(0, weight=1)
        resultados_frame.rowconfigure(0, weight=1)
        
     # Treeview para resultados
        columns = ('titulo', 'autor', 'genero', 'año', 'puntuacion')
        self.tree = ttk.Treeview(resultados_frame, columns=columns, show='headings', height=15)
        
 # Configurar columnas
        self.tree.heading('titulo', text='Título')
        self.tree.heading('autor', text='Autor')
        self.tree.heading('genero', text='Género')
        self.tree.heading('año', text='Año')
        self.tree.heading('puntuacion', text='Puntuación')
        
        self.tree.column('titulo', width=250)
        self.tree.column('autor', width=150)
        self.tree.column('genero', width=120)
        self.tree.column('año', width=60)
        self.tree.column('puntuacion', width=80)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(resultados_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        #  info
        detalles_frame = ttk.LabelFrame(main_frame, text="Informacion del Libro", padding="10")
        detalles_frame.grid(row=3, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        detalles_frame.columnconfigure(1, weight=1)
        
        # Tablas de detalles
        ttk.Label(detalles_frame, text="Título:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.titulo_var = tk.StringVar()
        ttk.Label(detalles_frame, textvariable=self.titulo_var, wraplength=400).grid(row=0, column=1, sticky=tk.W, pady=2)
        
        ttk.Label(detalles_frame, text="Autor:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.autor_var = tk.StringVar()
        ttk.Label(detalles_frame, textvariable=self.autor_var).grid(row=1, column=1, sticky=tk.W, pady=2)
        
        ttk.Label(detalles_frame, text="Género:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.genero_var = tk.StringVar()
        ttk.Label(detalles_frame, textvariable=self.genero_var).grid(row=2, column=1, sticky=tk.W, pady=2)
        
        ttk.Label(detalles_frame, text="Año:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.año_var = tk.StringVar()
        ttk.Label(detalles_frame, textvariable=self.año_var).grid(row=3, column=1, sticky=tk.W, pady=2)
        
        ttk.Label(detalles_frame, text="Descripcion:").grid(row=4, column=0, sticky=tk.NW, pady=2)
        self.descripcion_text = scrolledtext.ScrolledText(detalles_frame, width=50, height=4, wrap=tk.WORD)
        self.descripcion_text.grid(row=4, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=2)
        self.descripcion_text.config(state=tk.DISABLED)
        


        self.tree.bind('<<TreeviewSelect>>', self.mostrar_detalles)
        
        # Estadísticas
        self.estadisticas_var = tk.StringVar()
        estadisticas_label = ttk.Label(main_frame, textvariable=self.estadisticas_var)
        estadisticas_label.grid(row=4, column=0, columnspan=4, pady=10)
        
        # Configurar pesos
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=1)
        resultados_frame.rowconfigure(0, weight=1)
        resultados_frame.columnconfigure(0, weight=1)
        detalles_frame.rowconfigure(4, weight=1)
        detalles_frame.columnconfigure(1, weight=1)
        
    def buscar(self):
        busqueda = self.busqueda_var.get().strip()
        if not busqueda:
            messagebox.showwarning("Advertencia", "Por favor, ingresa algo para buscar.")
            return
        
        # Limpiar resultados anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Realizar búsqueda
        resultados = buscar_libros(busqueda)
        
        #  resul
        for id_libro, puntuacion in resultados:
            libro = libros_df[libros_df['id_libro'] == id_libro].iloc[0]
            self.tree.insert('', tk.END, values=(
                libro['titulo'],
                libro['autor'],
                libro['genero'],
                libro['año_publicacion'],
                f"{puntuacion:.2f}"
            ), tags=(str(id_libro),))
        
        #  estadísticas
        self.estadisticas_var.set(f"Encontrados {len(resultados)} libros para: '{busqueda}'")
        
    def limpiar_resultados(self):
        self.busqueda_var.set("")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.limpiar_detalles()
        self.estadisticas_var.set("")
        
    def limpiar_detalles(self):
        self.titulo_var.set("")
        self.autor_var.set("")
        self.genero_var.set("")
        self.año_var.set("")
        self.descripcion_text.config(state=tk.NORMAL)
        self.descripcion_text.delete(1.0, tk.END)
        self.descripcion_text.config(state=tk.DISABLED)
        
    def mostrar_detalles(self, event):
        selection = self.tree.selection()
        if not selection:
            return
            
        item = self.tree.item(selection[0])
        id_libro = int(item['tags'][0])
        libro = libros_df[libros_df['id_libro'] == id_libro].iloc[0]
        
        self.titulo_var.set(libro['titulo'])
        self.autor_var.set(libro['autor'])
        self.genero_var.set(libro['genero'])
        self.año_var.set(str(libro['año_publicacion']))
        
        self.descripcion_text.config(state=tk.NORMAL)
        self.descripcion_text.delete(1.0, tk.END)
        self.descripcion_text.insert(tk.END, libro['descripcion_breve'])
        self.descripcion_text.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = BuscadorLibrosApp(root)
    root.mainloop()