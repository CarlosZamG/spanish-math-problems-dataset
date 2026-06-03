from pathlib import Path
from wordcloud import WordCloud
import matplotlib.pyplot as plt


plt.rcParams.update(
        {
            "font.size": 16,
            "font.family": "serif",
            "text.usetex": True,
            "figure.subplot.top": 0.9,
            "figure.subplot.right": 0.9,
            "figure.subplot.left": 0.15,
            "figure.subplot.bottom": 0.12,
            "figure.subplot.hspace": 0.4,
            "savefig.dpi": 1000,
            "savefig.format": "svg",
            "axes.titlesize": 16,
            "axes.labelsize": 18,
            "axes.axisbelow": True,
            "xtick.direction": "in",
            "ytick.direction": "in",
            "xtick.major.size": 5,
            "xtick.minor.size": 2.25,
            "xtick.major.pad": 7.5,
            "xtick.minor.pad": 7.5,
            "ytick.major.pad": 7.5,
            "ytick.minor.pad": 7.5,
            "ytick.major.size": 5,
            "ytick.minor.size": 2.25,
            "xtick.labelsize": 16,
            "ytick.labelsize": 16,
            "legend.fontsize": 16,
            "legend.framealpha": 1,
            "figure.titlesize": 16,
            "lines.linewidth": 2,
        }
    )


STOPWORDS = ["sean", "sea","se",
                "tal", "que", "tales",
                "la", "las","el", "lo", "los",
                "si", "solo","entonces",
                "en","es", "son", "sin",
                "por", "para",
                "de", "del", "con",
                "un", "una", "uno", "unos", "unas",
                "tiene", "sugerencia", "pista", "nota"
                "donde", "sobre",
                "cualquier", "cualesquiera", "cualquiera", "cualesquier","cual", "cuales",
                "todo", "todos", "nada", "ningun", "toda", "todas",
                "cada", "siguiente", "anterior", "donde",
                "siguientes", "anteriores", "no"]


LEMATIZATION = {"demuestra":"demostrar",
                "demuestre":"demostrar",
                "demuestrese":"demostrar",
                "pruebe":"demostrar",
                "prueba":"demostrar",
                "probar":"demostrar",
                "probando":"demostrar",
                "probado":"demostrar",
                "probada":"demostrar",
                "pruebese":"demostrar",
                "mostrar":"demostrar",
                "muestre":"demostrar",
                "muestra":"demostrar",
                "mostrado":"demostrar",
                "mostrada":"demostrar",
                "mostrando":"demostrar",
                "demostrando":"demostrar",
                "demostrado":"demostrar",
                "demostrada":"demostrar",
                "proporciona":"proporcionar",
                "proporcione":"proporcionar",
                "proporcionando":"proporcionar",
                "proporcionado":"proporcionar",
                "menciona":"mencionar",
                "mencione":"mencionar",
                "mencionado":"mencionar",
                "mencionando":"mencionar",
                "mencionada":"mencionar",
                "calculo":"calcular",
                "calculos":"calcular",
                "calcule":"calcular",
                "calcula":"calcular",
                "calculamos":"calcular",
                "calculando":"calcular",
                "calculada":"calcular",
                "calculado":"calcular",
                "calculadas":"calcular",
                "calculados":"calcular",
                "conjuntos":"conjunto",
                "subconjuntos":"conjunto",
                "subconjunto":"conjunto",
                "defina":"definir",
                "definida":"definir",
                "definido":"definir",
                "definidas":"definir",
                "definidos":"definir",
                "define":"definir",
                "definiendo":"definir",
                "definamos":"definir",
                "definimos":"definir",
                "definicion":"definir",
                "definiciones":"definir",
                "sucesiones":"sucesion",
                "subsucesiones":"sucesion",
                "subsucesion":"sucesion",
                "cuerpo":"campo",
                "cuerpos":"campo",
                "subcuerpo":"campo",
                "subcuerpos":"campo",
                "subcampo":"campo",
                "subcampos":"campo",
                "campos":"campo",
                "espacios":"espacio",
                "subespacio":"espacio",
                "subespacios":"espacio",
                "planos":"plano",
                "subplano":"plano",
                "subplanos":"plano",
                "supon":"suponer",
                "suponga":"suponer",
                "suponiendo":"suponer",
                "supuesto":"suponer",
                "supuestos":"suponer",
                "suponiendo":"suponer",
                "metricos":"metrico",
                "metrica":"metrico",
                "metricas":"metrico",
                "vectores":"vector",
                "vectorial":"vector",
                "puntos":"punto",
                "coordenadas":"coordenada",
                "coordenado":"coordenada",
                "coordenados":"coordenada",
                "vacios":"vacio",
                "monedas":"moneda",
                "dados":"dado",
                "funciones":"funcion",
                "elementos":"elemento",
                "numeros":"numero",
                "finitos":"finito",
                "finita":"finito",
                "finitas":"finito",
                "infinitos":"infinito",
                "infinitas":"infinito",
                "infinita":"infinito",
                "dominios":"dominio",
                "soluciones":"solucion",
                "grupos":"grupo",
                "subgrupos":"grupo",
                "subgrupo":"grupo",
                "anillos":"anillo",
                "subanillos":"anillo",
                "subanillo":"anillo",
                "convergente":"converge",
                "convergencia":"converge",
                "convergentes":"converge",
                "convergencias":"converge",
                "divergente":"diverge",
                "divergencia":"diverge",
                "divergentes":"diverge",
                "divergencias":"diverge",
                "normales":"normal",
                "todos":"todo",
                "clases":"clase",
                "reales":"real",
                "complejos":"complejo",
                "racionales":"racional",
                "irracionales":"irracional",
                "intervalos":"intervalo",
                "unitarios":"unitario",
                "primos":"primo",
                "numeros":"numero",
                "enteros":"entero",
                "ejes":"eje",
                "valores":"valor",
                "valuado":"valor",
                "valuada":"valor",
                "barajas":"baraja",
                "barajado":"baraja",
                "barajada":"baraja",
                "jugar":"juego",
                "jugador":"juego",
                "jugadores":"juego",
                "juegos":"juego",
                "jugado":"juego",
                "jugada":"juego",
                "cartas":"carta",
                "medias":"media",
                "distribuidas":"distribucion",
                "distribuida":"distribucion",
                "distribuidos":"distribucion",
                "distribuido":"distribucion",
                "distribuciones":"distribucion",
                "variables":"variable",
                "aleatorios":"aleatorio",
                "aleatoria":"aleatorio",
                "aleatorias":"aleatorio",
                "independientes":"independiente",
                "submartingala":"martingala",
                "submartingalas":"martingala",
                "martingalas":"martingala",
                "supermartingala":"martingala",
                "supermartingalas":"martingala",
                "positivos":"positivo",
                "positivas":"positivo",
                "positiva":"positivo",
                "negativos":"negativo",
                "negativas":"negativo",
                "negativa":"negativo",
                "polinomios":"polinomio",
                "polinomial":"polinomio",
                "raices":"raiz",
                "rectas":"recta",
                "lineas":"linea",
                "circulos":"circulo",
                "radios":"radio",
                "derivadas":"derivada",
                "derivable":"derivada",
                "derivables":"derivada",
                "continuas":"continua",
                "analiticas":"analitica",
                "analiticidad":"analitica",
                "armonicas":"armonica",
                "integrales":"integral",
                "integrable":"integral",
                "integrables":"integral",
                "esperanzas":"esperanza",
                "condicionales":"condicional",
                "probable":"probabilidad",
                "probables":"probabilidad",
                "probabilidades":"probabilidad",
                "eventos":"evento",
                "eventual":"evento",
                "eventualmente":"evento",
                "existen":"existe",
                "existencia":"existe",
                "parciales":"parcial",
                "separados":"separado",
                "separables":"separado",
                "separada":"separado",
                "separadas":"separado",
                "discretos":"discreto",
                "discretas":"discreto",
                "discreta":"discreto",
                "encuentre":"encontrar",
                "encuentra":"encontrar"
                }


def prepocess(old_list, STOPWORDS, LEMATIZATION):
    new_list = []
    for prob in old_list:
        # Replace uppercase for lowercase
        new_prob = prob.lower()
        # Remove special characters
        new_prob = new_prob.replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u")
        # Remove puntuation marks
        new_prob = new_prob.replace(",","").replace(".","").replace(":","")
        # Apply lematization
        for k in LEMATIZATION:
            new_prob = new_prob.replace(f" {k} ", f" {LEMATIZATION[k]} ")
        # Remove stopwords
        for word in STOPWORDS:
            new_prob = new_prob.replace(f" {word} ", " ")

        prob_list = new_prob.split()
        if prob_list[0] in STOPWORDS:
            prob_list = prob_list[1:]
        if prob_list[0] in LEMATIZATION:
            prob_list[0] = LEMATIZATION[prob_list[0]]
        if prob_list[-1] in STOPWORDS:
            prob_list = prob_list[:-1]
        if prob_list[-1] in LEMATIZATION:
            prob_list[-1] = LEMATIZATION[prob_list[-1]]

        new_prob = " ".join(prob_list)
        new_list.append(new_prob)

    return new_list


def remove_first_numbers(old_list):
    new_list = []

    for problem in old_list:
        split_prob = problem.split()
        new_prob = " ".join(split_prob[1:])
        new_list.append(new_prob)

    return new_list


def load_preprocessed_dataset(display = False):
    
    # Dataset path
    BASE_DIR = Path(__file__).resolve().parent
    DATAPATH = BASE_DIR.parent / "dataset"

    # Open each dataset file
    with open(DATAPATH / "abstract_problems.md", encoding='utf-8') as f_abstract:
        abstract_list = f_abstract.read().split("---")

    with open(DATAPATH / "proba_problems.md", encoding='utf-8') as f_proba:
        proba_list = f_proba.read().split("---")

    with open(DATAPATH / "real_problems.md", encoding='utf-8') as f_real:
        real_list = f_real.read().split("---")
    
    with open(DATAPATH / "complex_problems.md", encoding='utf-8') as f_complex:
        complex_list = f_complex.read().split("---")

    if display:
        # Show dataset info 
        print("Problemas de Álgebra Abstracta:", len(abstract_list))
        print("Problemas de Probabilidad:", len(proba_list))
        print("Problemas de Análisis Real:", len(real_list))
        print("Problemas de Análisis Complejo:", len(complex_list))
        print("Total:", len(abstract_list) + len(proba_list) + len(real_list) + len(complex_list))

    # Remove numeration
    new_abstract = remove_first_numbers(abstract_list)
    new_proba = remove_first_numbers(proba_list)
    new_real = remove_first_numbers(real_list)
    new_complex = remove_first_numbers(complex_list)

    # Preprocess data
    new_abstract = prepocess(new_abstract, STOPWORDS, LEMATIZATION)
    new_proba = prepocess(new_proba, STOPWORDS, LEMATIZATION)
    new_real = prepocess(new_real, STOPWORDS, LEMATIZATION)
    new_complex = prepocess(new_complex, STOPWORDS, LEMATIZATION)

    return new_abstract, new_proba, new_real, new_complex


if __name__ == "__main__":

    new_abstract, new_proba, new_real, new_complex = load_preprocessed_dataset(display = True)

    # Generate Wordcloud image
    all_problems = new_abstract + new_proba + new_real + new_complex
    text = " ".join(prob for prob in all_problems)
    wordcloud = WordCloud(width=800, height=400,
                        font_path = "cmunbx.ttf", colormap="ocean",
                        background_color="white").generate(text)
    plt.figure(figsize=(10,7))
    plt.imshow(wordcloud, interpolation = "bilinear")
    plt.axis("off")
    plt.title("Spanish Math Problems Dataset", fontsize=22)
    plt.savefig('wordcloud.png')
