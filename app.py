# app.py
import streamlit as st
import folium
import pandas as pd
from streamlit_folium import folium_static
from data import CUENCA_NODES, GRAPH_EDGES
from astar import AStarPathFinder
from utils import haversine_distance

st.set_page_config(page_title="Ruta Óptima Cuenca", layout="wide")

st.title("🗺️ Optimización de Rutas en Cuenca con Algoritmo A*")

# Selección de puntos
start = st.selectbox("Selecciona el punto de inicio:", list(CUENCA_NODES.keys()))
goal = st.selectbox("Selecciona el destino:", list(CUENCA_NODES.keys()))

# Ejecución del algoritmo
if start and goal and st.button("Calcular Ruta Más Corta"):
    pathfinder = AStarPathFinder(CUENCA_NODES, GRAPH_EDGES)
    path, distance, explored = pathfinder.find_path(start, goal)

    if path:
        st.success(f"Ruta más corta encontrada: {' → '.join(path)}")
        st.info(f"Distancia total: {distance:.2f} km | Nodos explorados: {explored}")

        # Crear mapa centrado en Cuenca
        mapa = folium.Map(location=[-2.9, -79.0], zoom_start=13, control_scale=True)

        # Marcar inicio y destino
        folium.Marker(
            location=[CUENCA_NODES[start]["lat"], CUENCA_NODES[start]["lon"]],
            popup=f"Inicio: {start}",
            icon=folium.Icon(color="green")
        ).add_to(mapa)

        folium.Marker(
            location=[CUENCA_NODES[goal]["lat"], CUENCA_NODES[goal]["lon"]],
            popup=f"Destino: {goal}",
            icon=folium.Icon(color="red")
        ).add_to(mapa)

        # Dibujar la ruta
        coordinates = [
            [CUENCA_NODES[node]["lat"], CUENCA_NODES[node]["lon"]]
            for node in path
        ]
        folium.PolyLine(
            locations=coordinates, color="blue", weight=5, opacity=0.8
        ).add_to(mapa)

        # Mostrar mapa
        folium_static(mapa, width=900, height=600)

        # -------------------------------------------------------------
        # Crear tabla de detalles de la ruta
        # -------------------------------------------------------------
        segment_distances = []
        cumulative_distances = []
        total = 0.0

        for i in range(len(path) - 1):
            node_a = CUENCA_NODES[path[i]]
            node_b = CUENCA_NODES[path[i + 1]]
            seg_dist = haversine_distance(node_a["lat"], node_a["lon"], node_b["lat"], node_b["lon"])
            total += seg_dist
            segment_distances.append(seg_dist)
            cumulative_distances.append(total)

        # Añadimos una fila para el destino final (distancias vacías)
        segment_distances.append(0.0)
        cumulative_distances.append(total)

        # Construir DataFrame
        detalles = pd.DataFrame({
            "Ruta": [f"{i+1}" for i in range(len(path))],
            "Lugar": path,
            "Descripción": [CUENCA_NODES[p]["descripcion"] for p in path],
            "Latitud": [CUENCA_NODES[p]["lat"] for p in path],
            "Longitud": [CUENCA_NODES[p]["lon"] for p in path],
            "Distancia Segmento (km)": [round(d, 3) for d in segment_distances],
            "Distancia Acumulada (km)": [round(d, 3) for d in cumulative_distances]
        })

        # Mostrar tabla
        st.subheader("📊 Detalles de la Ruta")
        st.dataframe(detalles, use_container_width=True)

    else:
        st.error("No se encontró una ruta posible.")
