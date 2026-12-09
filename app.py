# ==============================================================================
# MODELO RELACIONAL NORMALIZADO (PostgreSQL - Caderneta Digital)
# ==============================================================================

from datetime import datetime, timezone
from flask import app, flash, render_template, request, request, session, session
from werkzeug.security import check_password_hash, generate_password_hash

# 1. UTILIZADORES E CONTROLO DE ACESSO (RBAC)
class Utilizador(db.Model):
    __tablename__ = "utilizadores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    # Identificador único sempre em minúsculas (e-mail institucional)
    identificador = db.Column(db.String(100), unique=True, nullable=False, index=True)
    palavra_passe_hash = db.Column(db.Text, nullable=False)
    # Domínio restrito aos 3 perfis acordados
    perfil = db.Column(db.String(30), nullable=False) # 'direcao', 'coordenador', 'professor_funcionario'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    ultimo_login = db.Column(db.DateTime, nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def definir_senha(self, senha_limpa):
        self.palavra_passe_hash = generate_password_hash(senha_limpa)

    def verificar_senha(self, senha_limpa):
        return check_password_hash(self.palavra_passe_hash, senha_limpa)


# 2. CURSOS TÉCNICOS
class Curso(db.Model):
    __tablename__ = "cursos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False) # Ex.: 'INFO', 'ELEC'
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relacionamento 1:N com turmas (impede exclusão em cascata acidental)
    turmas = db.relationship("Turma", backref="curso", lazy=True, passive_deletes=False)


# 3. TURMAS
class Turma(db.Model):
    __tablename__ = "turmas"

    id = db.Column(db.Integer, primary_key=True)
    curso_id = db.Column(db.Integer, db.ForeignKey("cursos.id", ondelete="RESTRICT"), nullable=False)
    codigo = db.Column(db.String(30), unique=True, nullable=False) # Ex.: 'INF-10A-M'
    nome = db.Column(db.String(100), nullable=False)
    classe = db.Column(db.String(10), nullable=False) # '10.ª', '11.ª', '12.ª', '13.ª'
    turno = db.Column(db.String(20), nullable=False)   # 'Manhã', 'Tarde'
    ano_letivo = db.Column(db.String(15), nullable=False) # '2026/2027'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    alunos = db.relationship("Aluno", backref="turma", lazy=True, passive_deletes=False)


# 4. ALUNOS (Dados estritamente fictícios - Lei 22/11)
class Aluno(db.Model):
    __tablename__ = "alunos"

    id = db.Column(db.Integer, primary_key=True)
    turma_id = db.Column(db.Integer, db.ForeignKey("turmas.id", ondelete="RESTRICT"), nullable=False)
    numero_processo = db.Column(db.String(30), unique=True, nullable=False)
    nome_completo = db.Column(db.String(150), nullable=False)
    data_nascimento = db.Column(db.Date, nullable=True)
    genero = db.Column(db.String(1), nullable=True) # 'M', 'F'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


# ==============================================================================
# Dados para Inicialização (seeds)
# ==============================================================================

def inicializar_dados_academicos():
    """Cria o utilizador de topo da Direção e os cursos base se não existirem."""
    try:
        # 1. Utilizador Direção Geral
        dir_existente = Utilizador.query.filter_by(identificador="direcao@isptec.co.ao").first()
        if not dir_existente:
            diretor = Utilizador(
                nome="Direção Pedagógica",
                identificador="direcao@isptec.co.ao",
                perfil="direcao",
                ativo=True
            )
            diretor.definir_senha("Direcao2026!")
            db.session.add(diretor)
            print("Conta da Direção criada: direcao@isptec.co.ao")

        # 2. Coordenador de Turno Exemplo
        coord_existente = Utilizador.query.filter_by(identificador="coord.manha@isptec.co.ao").first()
        if not coord_existente:
            coord = Utilizador(
                nome="Coordenador Turno Manhã",
                identificador="coord.manha@isptec.co.ao",
                perfil="coordenador",
                ativo=True
            )
            coord.definir_senha("Coord2026!")
            db.session.add(coord)
            print("Conta do Coordenador criada: coord.manha@isptec.co.ao")

        # 3. Cursos Técnicos Base
        if Curso.query.count() == 0:
            cursos_iniciais = [
                Curso(codigo="INFO", nome="Técnico de Informática", descricao="Desenvolvimento e Redes"),
                Curso(codigo="ELEC", nome="Técnico de Eletricidade", descricao="Instalações e Automação"),
                Curso(codigo="MEC", nome="Técnico de Mecânica", descricao="Manutenção e Maquinação")
            ]
            db.session.bulk_save_objects(cursos_iniciais)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro ao inicializar dados: {e}")


# ==============================================================================
# Lógica de Autenticação e Redirecionamento por Perfil
# ==============================================================================

@app.route("/login", methods=["GET", "POST"])
def login():
    if "utilizador_id" in  session:
        return redirecionar_por_perfil(session.get("utilizador_perfil"))

    if request.method == "POST":
        identificador = request.form.get("identificador", "").strip().lower()
        palavra_passe = request.form.get("palavra_passe", "")

        if not identificador or not palavra_passe:
            flash("Preencha o identificador e a palavra-passe.", "danger")
            return render_template("login.html")

        # Consulta parametrizada segura contra SQL Injection
        utilizador = Utilizador.query.filter_by(identificador=identificador, ativo=True).first()

        if utilizador is None or not utilizador.verificar_senha(palavra_passe):
            flash("Identificador ou palavra-passe incorretos.", "danger")
            return render_template("login.html")

        # Inicia sessão limpa
        session.clear()
        session["utilizador_id"] = utilizador.id
        session["utilizador_nome"] = utilizador.nome
        session["utilizador_perfil"] = utilizador.perfil

        # Atualiza a data do último login
        utilizador.ultimo_login = datetime.now(timezone.utc)
        db.session.commit()

        flash(f"Bem-vindo, {utilizador.nome}!", "success")
        return redirecionar_por_perfil(utilizador.perfil)

    return render_template("login.html")

def redirecionar_por_perfil(perfil):
    """Encaminha o utilizador para a sua respetiva área de trabalho."""
    if perfil == "direcao":
        return redirect(url_for("painel_direcao"))
    elif perfil == "coordenador":
        return redirect(url_for("painel_coordenador"))
    else:
        return redirect(url_for("painel_consulta"))


