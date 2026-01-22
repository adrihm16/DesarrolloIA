usuarios_intereses = {
    "Ana": {"Python", "Machine Learning", "Data Science", "Música"},
    "Carlos": {"JavaScript", "React", "Node.js", "Videojuegos"},
    "Elena": {"Python", "Data Science", "Estadística", "Lectura"},
    "David": {"Python", "Django", "PostgreSQL", "Música"},
    "Lucía": {"Música", "Viajes", "Cocina"} # Usuario con poca coincidencia
}

def encontrar_usuarios_similares(usuario, minimo_coincidencias=2):
    if usuario not in usuarios_intereses:
        return []
    
    mis_intereses = usuarios_intereses[usuario]
    similares = []
    
    for otro_usuario, intereses_otro in usuarios_intereses.items():
        # No compararse con uno mismo
        if usuario == otro_usuario:
            continue
            
        #elementos comunes
        coincidencias = mis_intereses.intersection(intereses_otro)
        
        if len(coincidencias) >= minimo_coincidencias:
            similares.append(otro_usuario)
            
    return similares

def recomendar_intereses(usuario):
    if usuario not in usuarios_intereses:
        return "Usuario no encontrado"
        
    similares = encontrar_usuarios_similares(usuario)
    mis_intereses = usuarios_intereses[usuario]
    recomendaciones_totales = set()
    
    print(f"analisis para {usuario}")
    print(f"Usuarios similres: {similares}")
    
    for nombre_similar in similares:
        intereses_similar = usuarios_intereses[nombre_similar]
        
        #Lo que ellos tienen - lo que yo tengo
        nuevos_intereses = intereses_similar.difference(mis_intereses)
        
        #Añadir a las recomendaciones globales
        recomendaciones_totales.update(nuevos_intereses)
    
    return list(recomendaciones_totales)

print(recomendar_intereses("Ana"))
