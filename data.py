# data.py
CUENCA_NODES = {
    "Catedral Nueva": {"lat": -2.8975, "lon": -79.005, "descripcion": "Centro histórico de Cuenca"},
    "Parque Calderón": {"lat": -2.89741, "lon": -79.00438, "descripcion": "Corazón de Cuenca"},
    "Puente Roto": {"lat": -2.90423, "lon": -79.00142, "descripcion": "Monumento histórico"},
    "Museo Pumapungo": {"lat": -2.90607, "lon": -78.99681, "descripcion": "Museo de antropología"},
    "Terminal Terrestre": {"lat": -2.89222, "lon": -78.99277, "descripcion": "Terminal de autobuses"},
    "Mirador de Turi": {"lat": -2.92583, "lon": -79.0040, "descripcion": "Mirador con vista panorámica"},
    "Universidad de Cuenca": {"lat": -2.9014, "lon": -79.0041, "descripcion": "Centro educativo"},
    "Parque de la Madre": {"lat": -2.9027, "lon": -79.0048, "descripcion": "Espacio recreativo"},
    "Río Tomebamba": {"lat": -2.9039, "lon": -79.0002, "descripcion": "Río principal de Cuenca"},
    "Plaza San Sebastián": {"lat": -2.8991, "lon": -79.0105, "descripcion": "Zona cultural y artística"},
    "Aeropuerto Mariscal La Mar": {"lat": -2.8894, "lon": -78.9844, "descripcion": "Aeropuerto local"}
}

GRAPH_EDGES = {
    "Catedral Nueva": ["Parque Calderón", "Puente Roto", "Museo Pumapungo", "Parque de la Madre"],
    "Parque Calderón": ["Catedral Nueva", "Terminal Terrestre", "Puente Roto", "Parque de la Madre"],
    "Puente Roto": ["Catedral Nueva", "Parque Calderón", "Museo Pumapungo", "Mirador de Turi", "Río Tomebamba"],
    "Museo Pumapungo": ["Catedral Nueva", "Puente Roto", "Terminal Terrestre"],
    "Terminal Terrestre": ["Parque Calderón", "Museo Pumapungo", "Mirador de Turi", "Aeropuerto Mariscal La Mar"],
    "Mirador de Turi": ["Puente Roto", "Terminal Terrestre"],
    "Universidad de Cuenca": ["Parque de la Madre", "Puente Roto"],
    "Parque de la Madre": ["Universidad de Cuenca", "Parque Calderón", "Catedral Nueva"],
    "Río Tomebamba": ["Puente Roto", "Museo Pumapungo"],
    "Plaza San Sebastián": ["Catedral Nueva", "Parque Calderón"],
    "Aeropuerto Mariscal La Mar": ["Terminal Terrestre"]
}
