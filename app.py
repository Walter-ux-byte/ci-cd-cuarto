
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nova | Landing Page</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
            scroll-behavior: smooth;
        }

        body {
            background: #0f172a;
            color: white;
        }

        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 25px 8%;
            background: #111c33;
        }

        .logo {
            font-size: 28px;
            font-weight: bold;
            color: #38bdf8;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 25px;
            transition: .3s;
        }

        nav a:hover {
            color: #38bdf8;
        }

        .hero {
            min-height: 85vh;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 60px 8%;
            gap: 40px;
        }

        .hero-content {
            max-width: 600px;
        }

        .hero h1 {
            font-size: clamp(40px, 6vw, 65px);
            line-height: 1.1;
            margin-bottom: 25px;
        }

        .hero h1 span {
            color: #38bdf8;
        }

        .hero p {
            color: #cbd5e1;
            font-size: 18px;
            line-height: 1.7;
            margin-bottom: 30px;
        }

        .btn {
            display: inline-block;
            background: #38bdf8;
            color: #0f172a;
            padding: 15px 30px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: bold;
            transition: .3s;
        }

        .btn:hover {
            background: #0ea5e9;
            transform: translateY(-3px);
        }

        .hero-image {
            width: 45%;
            max-width: 500px;
            height: 350px;
            border-radius: 25px;
            background: linear-gradient(135deg, #2563eb, #06b6d4);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 100px;
            box-shadow: 0 20px 60px #0005;
        }

        .services {
            padding: 80px 8%;
            background: #111c33;
            text-align: center;
        }

        .services h2 {
            font-size: 38px;
            margin-bottom: 15px;
        }

        .subtitle {
            color: #94a3b8;
            margin-bottom: 45px;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .card {
            background: #1e293b;
            padding: 35px 25px;
            border-radius: 15px;
            transition: .3s;
        }

        .card:hover {
            transform: translateY(-8px);
            background: #263750;
        }

        .card .icon {
            font-size: 45px;
            margin-bottom: 20px;
        }

        .card h3 {
            margin-bottom: 15px;
            color: #38bdf8;
        }

        .card p {
            color: #cbd5e1;
            line-height: 1.6;
        }

        .contact {
            text-align: center;
            padding: 90px 20px;
        }

        .contact h2 {
            font-size: 38px;
            margin-bottom: 20px;
        }

        .contact p {
            color: #cbd5e1;
            margin-bottom: 30px;
        }

        footer {
            background: #080f1e;
            padding: 25px;
            text-align: center;
            color: #94a3b8;
        }

        @media(max-width: 800px) {
            header {
                flex-direction: column;
                gap: 20px;
            }

            nav a {
                margin: 0 8px;
                font-size: 14px;
            }

            .hero {
                flex-direction: column;
                text-align: center;
            }

            .hero-image {
                width: 100%;
                height: 250px;
            }

            .cards {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

    <header>
        <div class="logo">NOVA.</div>

        <nav>
            <a href="#inicio">Inicio</a>
            <a href="#servicios">Servicios</a>
            <a href="#contacto">Contacto</a>
        </nav>
    </header>

    <section class="hero" id="inicio">

        <div class="hero-content">
            <h1>Transformamos tus ideas en <span>realidad digital</span></h1>

            <p>
                Descubre nuevas oportunidades para tu negocio.
                Creamos soluciones digitales innovadoras que
                impulsan tu crecimiento y llevan tus proyectos
                al siguiente nivel.
            </p>

            <a href="#contacto" class="btn">Comenzar ahora →</a>
        </div>

        <div class="hero-image">
            🚀
        </div>

    </section>

    <section class="services" id="servicios">

        <h2>Nuestros servicios</h2>

        <p class="subtitle">
            Soluciones diseñadas para impulsar tu crecimiento.
        </p>

        <div class="cards">

            <div class="card">
                <div class="icon">💻</div>
                <h3>Desarrollo Web</h3>
                <p>
                    Creamos páginas web modernas, rápidas,
                    atractivas y adaptables a cualquier dispositivo.
                </p>
            </div>

            <div class="card">
                <div class="icon">🎨</div>
                <h3>Diseño Creativo</h3>
                <p>
                    Diseños profesionales que transmiten
                    la identidad y personalidad de tu marca.
                </p>
            </div>

            <div class="card">
                <div class="icon">📈</div>
                <h3>Marketing Digital</h3>
                <p>
                    Estrategias digitales para mejorar tu
                    presencia online y atraer nuevos clientes.
                </p>
            </div>

        </div>

    </section>

    <section class="contact" id="contacto">

        <h2>¿Listo para comenzar?</h2>

        <p>
            Hagamos realidad tu próximo gran proyecto.
        </p>

        <a href="mailto:contacto@nova.com" class="btn">
            Contáctanos
        </a>

    </section>

    <footer>
        <p>© 2026 NOVA. Todos los derechos reservados.</p>
    </footer>

</body>
</html>
"""


@app.route("/")
def inicio():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
