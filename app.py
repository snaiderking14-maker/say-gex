from flask import Flask, render_template, request

app = Flask(__name__)

# Diccionario ampliado de fusiones con información detallada y nombres de archivos GIF
fusiones = {
    ("proton", "electron"): {
        "resultado": "neutron",
        "descripcion": "La fusión de un protón y un electrón forma un neutrón mediante el proceso de captura electrónica.",
        "cambios": "El protón (carga positiva) captura un electrón (carga negativa) y se transforma en un neutrón (neutro).",
        "componentes": "Protón (uud) + Electrón → Neutrón (udd)",
        "formula": "p⁺ + e⁻ → n⁰ + νₑ",
        "gif": "proton_electron.gif"  # Nombre del archivo GIF
    },
    ("quark", "antiquark"): {
        "resultado": "meson",
        "descripcion": "Los quarks y antiquarks se combinan para formar mesones, partículas mediadoras de la fuerza fuerte.",
        "cambios": "Un quark y su correspondiente antiquark se aniquilan y crean un nuevo par quark-antiquark que forma el mesón.",
        "componentes": "Quark + Antiquark → Mesón (pares quark-antiquark)",
        "formula": "q + q̄ → Mesón",
        "gif": "quark_antiquark.gif"  # Nombre del archivo GIF
    },
    ("electron", "positron"): {
        "resultado": "fotones gamma",
        "descripcion": "La aniquilación electrón-positrón produce fotones gamma de alta energía.",
        "cambios": "La materia (electrón) y antimateria (positrón) se aniquilan mutuamente, convirtiendo su masa en energía.",
        "componentes": "Electrón + Positrón → Energía (fotones γ)",
        "formula": "e⁻ + e⁺ → γ + γ",
        "gif": "electron_positron.gif"  # Nombre del archivo GIF
    },
    ("neutron", "proton"): {
        "resultado": "deuteron",
        "descripcion": "La fusión de un neutrón y un protón forma un deuterón, el núcleo del átomo de deuterio.",
        "cambios": "Bajo la fuerza nuclear fuerte, el neutrón y protón se unen formando el núcleo más simple después del hidrógeno.",
        "componentes": "Neutrón + Protón → Deuterón (núcleo de deuterio)",
        "formula": "n⁰ + p⁺ → d⁺",
        "gif": "neutron_proton.gif"  # Nombre del archivo GIF
    },
    ("neutrino", "antineutrino"): {
        "resultado": "boson Z",
        "descripcion": "La colisión de un neutrino y antineutrino puede producir un bosón Z, portador de la fuerza nuclear débil.",
        "cambios": "Estas partículas casi sin masa interactúan débilmente para formar un bosón vectorial masivo.",
        "componentes": "Neutrino + Antineutrino → Bosón Z",
        "formula": "ν + ν̄ → Z⁰",
        "gif": "neutrino_antineutrino.gif"  # Nombre del archivo GIF
    },
    ("foton", "foton"): {
        "resultado": "par electron-positron",
        "descripcion": "Dos fotones de alta energía pueden producir un par electrón-positrón mediante creación de pares.",
        "cambios": "La energía de los fotones se convierte en masa siguiendo E=mc², creando partícula y antipartícula.",
        "componentes": "Fotón + Fotón → Electrón + Positrón",
        "formula": "γ + γ → e⁻ + e⁺",
        "gif": "foton_foton.gif"  # Nombre del archivo GIF
    }
}

# GIF por defecto para fusiones desconocidas
gif_default = "mal.gif"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/fusionar', methods=['POST'])
def fusionar():
    # Obtener y normalizar las partículas
    p1 = request.form['particula1'].lower().strip()
    p2 = request.form['particula2'].lower().strip()
    
    # Verificar si la fusión existe (en cualquier orden)
    fusion_info = None
    for (part1, part2), info in fusiones.items():
        if (p1 == part1 and p2 == part2) or (p1 == part2 and p2 == part1):
            fusion_info = info
            break
    
    # Preparar datos para la plantilla
    data = {
        'particula1': p1.capitalize(),
        'particula2': p2.capitalize(),
        'exito': fusion_info is not None
    }
    
    if fusion_info:
        data['resultado'] = fusion_info['resultado'].capitalize()
        data['mensaje'] = f"¡Fusión exitosa! {data['particula1']} + {data['particula2']} = {data['resultado']}"
        data['gif'] = fusion_info['gif']
        # Añadir toda la información detallada
        data.update(fusion_info)
    else:
        data['resultado'] = "?"
        data['mensaje'] = f"¡Fusión inestable! {data['particula1']} y {data['particula2']} no producen una partícula conocida"
        data['descripcion'] = "No se conoce una reacción estable entre estas partículas con la tecnología actual."
        data['cambios'] = "Las partículas no interactúan de manera estable o la reacción requiere condiciones que no se pueden replicar."
        data['componentes'] = "Interacción desconocida"
        data['formula'] = "?"
        data['gif'] = gif_default
    
    return render_template('resultados.html', **data)

if __name__ == '__main__':
    app.run(debug=True)
