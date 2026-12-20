import os
from datetime import datetime, timezone, date, time
from functools import wraps
from dotenv import load_dotenv
from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

# Carrega as configurações secretas do ficheiro .env
load_dotenv()

# ==============================================================================
# INICIALIZAÇÃO DA APLICAÇÃO E CONFIGURAÇÃO DA BASE DE DADOS
# ==============================================================================
app = Flask(
    __name__,
    template_folder="frontend",
    static_folder="frontend",
    static_url_path="",
)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave_secreta_caderneta_2026")

database_url = os.getenv("DATABASE_URL")
if database_url and database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql+psycopg2://", 1)
elif database_url and database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


@app.after_request
def impedir_cache_de_paginas_protegidas(resposta):
    """Garante que páginas de sessão não reapareçam no histórico após logout."""
    resposta.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, private, max-age=0"
    resposta.headers["Pragma"] = "no-cache"
    resposta.headers["Expires"] = "0"
    return resposta


# ==============================================================================
# CONTROLO DE SESSÃO E DECORADORES DE ACESSO (RBAC)
# ==============================================================================
def utilizador_atual():
    """Devolve o Utilizador ativo na sessão ou None."""
    utilizador_id = session.get("utilizador_id")
    if utilizador_id is None:
        return None
    return db.session.get(Utilizador, utilizador_id)


def login_obrigatorio(funcao):
    """Impede acesso a rotas privadas se não houver sessão ativa."""
    @wraps(funcao)
    def verificar(*args, **kwargs):
        if utilizador_atual() is None:
            session.clear()
            flash("Inicie sessão para aceder a esta funcionalidade.", "danger")
            return redirect(url_for("login"))
        return funcao(*args, **kwargs)
    return verificar


def redirecionar_apos_login(perfil):
    """Encaminha o utilizador para o painel inicial adequado ao seu perfil."""
    if perfil == "professor_funcionario":
        return redirect(url_for("painel_professor"))
    elif perfil == "coordenador":
        return redirect(url_for("listar_ocorrencias"))
    return redirect(url_for("listar_alunos"))


# ==============================================================================
# TABELAS ASSOCIATIVAS N:M (PostgreSQL - Caderneta Digital)
# ==============================================================================
professor_turmas = db.Table(
    "professor_turmas",
    db.Column("utilizador_id", db.Integer, db.ForeignKey("utilizadores.id", ondelete="CASCADE"), primary_key=True),
    db.Column("turma_id", db.Integer, db.ForeignKey("turmas.id", ondelete="CASCADE"), primary_key=True),
)


# ==============================================================================
# MODELO RELACIONAL (PostgreSQL - Caderneta Digital)
# ==============================================================================

class Utilizador(db.Model):
    __tablename__ = "utilizadores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    identificador = db.Column(db.String(100), unique=True, nullable=False, index=True)
    palavra_passe_hash = db.Column(db.Text, nullable=False)
    perfil = db.Column(db.String(30), nullable=False)  # 'direcao', 'coordenador', 'professor_funcionario'
    cargo = db.Column(db.String(60), nullable=False, default="Professor")  # 'Professor', 'Secretário', 'Vigilante', 'Funcionário administrativo', 'Direcção'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    ultimo_login = db.Column(db.DateTime, nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    ocorrencias_registadas = db.relationship("Ocorrencia", backref="registado_por", lazy=True)
    turmas_lecionadas = db.relationship(
        "Turma",
        secondary=professor_turmas,
        backref=db.backref("professores", lazy=True),
        lazy=True,
    )

    def definir_senha(self, senha_limpa):
        self.palavra_passe_hash = generate_password_hash(senha_limpa)

    def verificar_senha(self, senha_limpa):
        return check_password_hash(self.palavra_passe_hash, senha_limpa)


class Curso(db.Model):
    __tablename__ = "cursos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    turmas = db.relationship("Turma", backref="curso", lazy=True, passive_deletes=False)


class Turma(db.Model):
    __tablename__ = "turmas"

    id = db.Column(db.Integer, primary_key=True)
    curso_id = db.Column(db.Integer, db.ForeignKey("cursos.id", ondelete="RESTRICT"), nullable=False)
    codigo = db.Column(db.String(30), unique=True, nullable=False)
    nome = db.Column(db.String(100), nullable=False)
    classe = db.Column(db.String(10), nullable=False)
    turno = db.Column(db.String(20), nullable=False)
    ano_letivo = db.Column(db.String(15), nullable=False)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    alunos = db.relationship("Aluno", backref="turma", lazy=True, passive_deletes=False)


class Aluno(db.Model):
    __tablename__ = "alunos"

    id = db.Column(db.Integer, primary_key=True)
    turma_id = db.Column(db.Integer, db.ForeignKey("turmas.id", ondelete="RESTRICT"), nullable=False)
    numero_processo = db.Column(db.String(30), unique=True, nullable=False)
    nome_completo = db.Column(db.String(150), nullable=False)
    data_nascimento = db.Column(db.Date, nullable=True)
    genero = db.Column(db.String(1), nullable=True)
    nome_encarregado = db.Column(db.String(150), default="Por registar")
    telefone_encarregado = db.Column(db.String(30), nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    ocorrencias_associadas = db.relationship("OcorrenciaAluno", backref="aluno", cascade="all, delete-orphan", lazy=True)
    medidas = db.relationship("Medida", backref="aluno", lazy=True)
    contactos = db.relationship("ContactoEncarregado", backref="aluno", cascade="all, delete-orphan", lazy=True)
    reunioes = db.relationship("Reuniao", backref="aluno", cascade="all, delete-orphan", lazy=True)


class Ocorrencia(db.Model):
    __tablename__ = "ocorrencias"

    id = db.Column(db.Integer, primary_key=True)
    registado_por_id = db.Column(db.Integer, db.ForeignKey("utilizadores.id", ondelete="RESTRICT"), nullable=False)
    tipo = db.Column(db.String(60), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    ocorrido_em = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    estado = db.Column(db.String(30), nullable=False, default="Aberta")
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    alunos_envolvidos = db.relationship("OcorrenciaAluno", backref="ocorrencia", cascade="all, delete-orphan", lazy=True)
    medidas = db.relationship("Medida", backref="ocorrencia", cascade="all, delete-orphan", lazy=True)


class OcorrenciaAluno(db.Model):
    __tablename__ = "ocorrencia_alunos"

    ocorrencia_id = db.Column(db.Integer, db.ForeignKey("ocorrencias.id", ondelete="CASCADE"), primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey("alunos.id", ondelete="RESTRICT"), primary_key=True)
    papel = db.Column(db.String(30), nullable=False, default="Envolvido")
    observacao = db.Column(db.Text, nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


# 7. MEDIDAS DISCIPLINARES APLICADAS (Atende RU08, RF04 / Issue #5)
class Medida(db.Model):
    __tablename__ = "medidas"

    id = db.Column(db.Integer, primary_key=True)
    ocorrencia_id = db.Column(db.Integer, db.ForeignKey("ocorrencias.id", ondelete="CASCADE"), nullable=False)
    aluno_id = db.Column(db.Integer, db.ForeignKey("alunos.id", ondelete="RESTRICT"), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    prazo = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(30), nullable=False, default="Por cumprir")  # 'Por cumprir', 'Cumprida', 'Em atraso', 'Não cumprida'
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


# 8. CONTACTOS COM ENCARREGADOS DE EDUCAÇÃO (Atende RU05, RU09 / RF08)
class ContactoEncarregado(db.Model):
    __tablename__ = "contactos_encarregados"

    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey("alunos.id", ondelete="CASCADE"), nullable=False)
    registado_por_id = db.Column(db.Integer, db.ForeignKey("utilizadores.id", ondelete="RESTRICT"), nullable=False)
    data_contacto = db.Column(db.Date, nullable=False)
    meio = db.Column(db.String(40), nullable=False)  # 'Chamada', 'Mensagem', 'Presencial'
    resumo = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    registado_por = db.relationship("Utilizador", lazy=True)


# 9. REUNIÕES COM ENCARREGADOS DE EDUCAÇÃO (Atende RU09 / RF08)
class Reuniao(db.Model):
    __tablename__ = "reunioes"

    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey("alunos.id", ondelete="CASCADE"), nullable=False)
    organizado_por_id = db.Column(db.Integer, db.ForeignKey("utilizadores.id", ondelete="RESTRICT"), nullable=False)
    data_reuniao = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    assunto = db.Column(db.Text, nullable=False)
    estado = db.Column(db.String(30), nullable=False, default="Agendada")  # 'Agendada', 'Realizada', 'Cancelada'
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    organizado_por = db.relationship("Utilizador", lazy=True)


# ==============================================================================
# INICIALIZAÇÃO DE DADOS (SEEDS)
# ==============================================================================
def inicializar_dados_academicos():
    """Cria os utilizadores padrão, cursos, turmas e alunos base se não existirem."""
    try:
        # 1. Direcção e Coordenador
        if not Utilizador.query.filter_by(identificador="direcao@escola.co.ao").first():
            diretor = Utilizador(
                nome="Ana Sapalo",
                identificador="direcao@escola.co.ao",
                perfil="direcao",
                cargo="Direcção",
                ativo=True,
            )
            diretor.definir_senha("Direcao2026!")
            db.session.add(diretor)

        if not Utilizador.query.filter_by(identificador="coordenador@escola.co.ao").first():
            coord = Utilizador(
                nome="Carlos Mbala",
                identificador="coordenador@escola.co.ao",
                perfil="coordenador",
                cargo="Professor",
                ativo=True,
            )
            coord.definir_senha("Coord2026!")
            db.session.add(coord)

        # 2. Professores Fictícios Iniciais (Lei n.º 22/11)
        professores_seed = [
            ("Teresa Quissanga", "professor@escola.co.ao", "Prof2026!"),
            ("João Baptista", "joao.baptista@escola.co.ao", "Prof2026!"),
            ("Pedro Calunga", "pedro.calunga@escola.co.ao", "Prof2026!"),
        ]
        for nome_p, email_p, senha_p in professores_seed:
            if not Utilizador.query.filter_by(identificador=email_p).first():
                novo_prof = Utilizador(
                    nome=nome_p,
                    identificador=email_p,
                    perfil="professor_funcionario",
                    cargo="Professor",
                    ativo=True,
                )
                novo_prof.definir_senha(senha_p)
                db.session.add(novo_prof)

        # 3. Cursos Base
        cursos_seed = [
            ("INFO", "Informática", "Técnico de Informática"),
            ("ELEC", "Electricidade", "Técnico de Electricidade"),
            ("MEC", "Mecânica", "Técnico de Mecânica"),
        ]
        for cod_c, nome_c, desc_c in cursos_seed:
            if not Curso.query.filter_by(codigo=cod_c).first():
                db.session.add(Curso(codigo=cod_c, nome=nome_c, descricao=desc_c))
        db.session.flush()

        # 4. Turmas Base (correspondentes aos ecrãs de interface)
        cursos_map = {c.codigo: c.id for c in Curso.query.all()}
        turmas_seed = [
            ("INF-10A-M", "INFO", "Informática 10.ª A", "10.ª", "Manhã"),
            ("INF-11A-M", "INFO", "Informática 11.ª A", "11.ª", "Manhã"),
            ("ELE-10B-T", "ELEC", "Electricidade 10.ª B", "10.ª", "Tarde"),
            ("MEC-12A-T", "MEC", "Mecânica 12.ª A", "12.ª", "Tarde"),
        ]
        for cod_t, curso_cod, nome_t, classe_t, turno_t in turmas_seed:
            if not Turma.query.filter_by(codigo=cod_t).first() and curso_cod in cursos_map:
                db.session.add(
                    Turma(
                        curso_id=cursos_map[curso_cod],
                        codigo=cod_t,
                        nome=nome_t,
                        classe=classe_t,
                        turno=turno_t,
                        ano_letivo="2026/2027",
                        ativo=True,
                    )
                )
        db.session.flush()

        # 5. Alunos Fictícios Base com Encarregados Fictícios (Lei n.º 22/11)
        turmas_map = {t.codigo: t.id for t in Turma.query.all()}
        alunos_seed = [
            ("2026/0142", "Mateus Kiala Domingos", "INF-10A-M", "M", True, "Paulo Domingos", "+244 900 000 142"),
            ("2026/0143", "Luzia Fernandes Cambuta", "INF-10A-M", "F", True, "Maria Cambuta", "+244 900 000 143"),
            ("2026/0098", "Tomás Ngola Gaspar", "INF-11A-M", "M", True, "António Gaspar", "+244 900 000 098"),
            ("2026/0101", "Joana Mendes Calunga", "INF-11A-M", "F", True, "Rosa Calunga", "+244 900 000 101"),
            ("2026/0117", "Rui Manuel Bumba", "ELE-10B-T", "M", True, "Manuel Bumba", "+244 900 000 117"),
            ("2026/0120", "Esperança Lutonadio", "ELE-10B-T", "F", False, "Por registar", None),
            ("2025/0211", "Cláudia Teixeira Xavier", "MEC-12A-T", "F", True, "José Xavier", "+244 900 000 211"),
            ("2025/0214", "Domingos Pedro Sebastião", "MEC-12A-T", "M", True, "Pedro Sebastião", "+244 900 000 214"),
        ]
        for proc_a, nome_a, turma_cod, gen_a, ativo_a, enc_a, tel_a in alunos_seed:
            existente = Aluno.query.filter_by(numero_processo=proc_a).first()
            if not existente and turma_cod in turmas_map:
                db.session.add(
                    Aluno(
                        turma_id=turmas_map[turma_cod],
                        numero_processo=proc_a,
                        nome_completo=nome_a,
                        genero=gen_a,
                        ativo=ativo_a,
                        nome_encarregado=enc_a,
                        telefone_encarregado=tel_a,
                    )
                )
            elif existente and (not existente.nome_encarregado or existente.nome_encarregado == "Por registar") and enc_a != "Por registar":
                existente.nome_encarregado = enc_a
                existente.telefone_encarregado = tel_a

        db.session.commit()

    except Exception as e:
        db.session.rollback()
        print(f"Erro ao inicializar dados: {e}")


# ==============================================================================
# ROTAS: PÁGINAS PRINCIPAIS E AUTENTICAÇÃO
# ==============================================================================
@app.route("/")
@app.route("/index.html")
def index():
    if utilizador_atual() is not None:
        return redirecionar_apos_login(session.get("utilizador_perfil"))
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
@app.route("/login.html", methods=["GET", "POST"])
def login():
    if utilizador_atual() is not None:
        return redirecionar_apos_login(session.get("utilizador_perfil"))

    if request.method == "POST":
        identificador = request.form.get("email", "").strip().lower()
        palavra_passe = request.form.get("senha", "")

        if not identificador or not palavra_passe:
            flash("Preencha o e-mail e a palavra-passe.", "danger")
            return render_template("login.html")

        utilizador = Utilizador.query.filter_by(identificador=identificador, ativo=True).first()

        if utilizador is None or not utilizador.verificar_senha(palavra_passe):
            flash("E-mail ou palavra-passe incorrectos.", "danger")
            return render_template("login.html")

        session.clear()
        session["utilizador_id"] = utilizador.id
        session["utilizador_nome"] = utilizador.nome
        session["utilizador_perfil"] = utilizador.perfil

        utilizador.ultimo_login = datetime.now(timezone.utc)
        db.session.commit()

        flash(f"Sessão iniciada com sucesso. Bem-vindo, {utilizador.nome}!", "ok")
        return redirecionar_apos_login(utilizador.perfil)

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Sessão terminada com sucesso.", "ok")
    return redirect(url_for("login"))


# ==============================================================================
# ROTAS: GESTÃO DE FUNCIONÁRIOS E PROFESSORES (Apenas Direcção - RU02)
# ==============================================================================
@app.route("/utilizadores", methods=["GET"])
@app.route("/utilizadores.html", methods=["GET"])
@login_obrigatorio
def listar_utilizadores():
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Acesso reservado exclusivamente à Direcção.", "danger")
        return redirecionar_apos_login(u_atual.perfil)

    funcionarios = Utilizador.query.order_by(Utilizador.nome.asc()).all()
    turmas_activas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()

    professores_sem_turma = [
        f for f in funcionarios
        if f.ativo and f.cargo == "Professor" and f.perfil != "coordenador" and len(f.turmas_lecionadas) == 0
    ]

    return render_template(
        "utilizadores.html",
        funcionarios=funcionarios,
        turmas=turmas_activas,
        professores_sem_turma=professores_sem_turma,
    )


@app.route("/utilizadores/novo", methods=["POST"])
@login_obrigatorio
def criar_utilizador():
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Apenas a Direcção pode registar novos funcionários.", "danger")
        return redirect(url_for("listar_alunos"))

    nome = request.form.get("nome", "").strip()
    identificador = request.form.get("mail", "").strip().lower()
    cargo = request.form.get("cargo", "").strip()
    senha = request.form.get("pass", "")

    if not (nome and identificador and cargo and len(senha) >= 8):
        flash("Preencha todos os campos obrigatórios (palavra-passe mínima de 8 caracteres).", "danger")
        return redirect(url_for("listar_utilizadores"))

    if cargo == "Direcção":
        perfil = "direcao"
    elif cargo == "Coordenador de Turno":
        perfil = "coordenador"
    else:
        perfil = "professor_funcionario"

    try:
        novo_u = Utilizador(
            nome=nome,
            identificador=identificador,
            perfil=perfil,
            cargo=cargo,
            ativo=True,
        )
        novo_u.definir_senha(senha)
        db.session.add(novo_u)
        db.session.commit()
        flash(f"Funcionário {nome} registado com sucesso.", "ok")
    except IntegrityError:
        db.session.rollback()
        flash(f"O e-mail '{identificador}' já se encontra registado.", "danger")

    return redirect(url_for("listar_utilizadores"))


@app.route("/utilizadores/<int:uid>/editar", methods=["POST"])
@login_obrigatorio
def editar_utilizador(uid):
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Apenas a Direcção pode editar funcionários.", "danger")
        return redirect(url_for("listar_alunos"))

    alvo = db.session.get(Utilizador, uid)
    if not alvo:
        flash("Funcionário não encontrado.", "danger")
        return redirect(url_for("listar_utilizadores"))

    nome = request.form.get("nome", "").strip()
    identificador = request.form.get("mail", "").strip().lower()
    cargo = request.form.get("cargo", "").strip()
    nova_senha = request.form.get("pass", "").strip()

    if nome:
        alvo.nome = nome
    if identificador:
        alvo.identificador = identificador
    if cargo:
        alvo.cargo = cargo
        if cargo == "Direcção":
            alvo.perfil = "direcao"
        elif cargo == "Coordenador de Turno":
            alvo.perfil = "coordenador"
        else:
            alvo.perfil = "professor_funcionario"
    if nova_senha and len(nova_senha) >= 8:
        alvo.definir_senha(nova_senha)

    try:
        db.session.commit()
        flash(f"Dados de {alvo.nome} actualizados com sucesso.", "ok")
    except IntegrityError:
        db.session.rollback()
        flash("Esse e-mail já está em uso por outro funcionário.", "danger")

    return redirect(url_for("listar_utilizadores"))


@app.route("/utilizadores/<int:uid>/alternar", methods=["POST"])
@login_obrigatorio
def alternar_utilizador(uid):
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Acesso não autorizado.", "danger")
        return redirect(url_for("listar_alunos"))

    alvo = db.session.get(Utilizador, uid)
    if alvo and alvo.id != u_atual.id:
        alvo.ativo = not alvo.ativo
        db.session.commit()
        estado_txt = "activado" if alvo.ativo else "desactivado"
        flash(f"Funcionário {alvo.nome} {estado_txt}.", "ok")
    elif alvo and alvo.id == u_atual.id:
        flash("Não pode desactivar a sua própria conta em sessão.", "danger")

    return redirect(url_for("listar_utilizadores"))


@app.route("/utilizadores/<int:uid>/enquadrar", methods=["POST"])
@login_obrigatorio
def enquadrar_professor_turma(uid):
    """Atribui uma turma a um professor (Secção 'Professores sem turma')."""
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Apenas a Direcção pode enquadrar professores em turmas.", "danger")
        return redirect(url_for("listar_alunos"))

    professor = db.session.get(Utilizador, uid)
    turma_id = request.form.get("turma_id", "").strip()

    if professor and turma_id and turma_id.isdigit():
        turma = db.session.get(Turma, int(turma_id))
        if turma and turma not in professor.turmas_lecionadas:
            professor.turmas_lecionadas.append(turma)
            db.session.commit()
            flash(f"Professor {professor.nome} enquadrado na turma {turma.codigo}.", "ok")

    return redirect(url_for("listar_utilizadores"))


# ==============================================================================
# ROTAS: TURMAS (CRIAR, LISTAR, EDITAR E DESATIVAR)
# ==============================================================================
@app.route("/turmas", methods=["GET"])
@app.route("/turmas.html", methods=["GET"])
@login_obrigatorio
def listar_turmas():
    mostrar_inactivas = request.args.get("inactivas") == "1"
    query = Turma.query
    if not mostrar_inactivas:
        query = query.filter_by(ativo=True)

    turmas = query.order_by(Turma.codigo.asc()).all()
    cursos = Curso.query.filter_by(ativo=True).all()
    return render_template("turmas.html", turmas=turmas, cursos=cursos, mostrar_inactivas=mostrar_inactivas)


@app.route("/turmas/nova", methods=["POST"])
@login_obrigatorio
def criar_turma():
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar turmas.", "danger")
        return redirect(url_for("listar_turmas"))

    codigo = request.form.get("cod", "").strip().upper()
    curso_nome = request.form.get("curso", "").strip()
    classe = request.form.get("classe", "").strip()
    turno = request.form.get("turno", "").strip()

    curso = Curso.query.filter_by(nome=curso_nome).first()
    if not curso:
        flash("Curso inválido seleccionado.", "danger")
        return redirect(url_for("listar_turmas"))

    try:
        nova_turma = Turma(
            curso_id=curso.id,
            codigo=codigo,
            nome=f"{curso.nome} {classe}",
            classe=classe,
            turno="Manhã" if turno.lower() in ("manha", "manhã") else "Tarde",
            ano_letivo="2026/2027",
            ativo=True,
        )
        db.session.add(nova_turma)
        db.session.commit()
        flash(f"Turma {codigo} guardada com sucesso!", "ok")
    except IntegrityError:
        db.session.rollback()
        flash(f"A turma com o código '{codigo}' já existe.", "danger")

    return redirect(url_for("listar_turmas"))


@app.route("/turmas/<int:tid>/editar", methods=["POST"])
@login_obrigatorio
def editar_turma(tid):
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para editar turmas.", "danger")
        return redirect(url_for("listar_turmas"))

    turma = db.session.get(Turma, tid)
    if not turma:
        flash("Turma não encontrada.", "danger")
        return redirect(url_for("listar_turmas"))

    codigo = request.form.get("cod", "").strip().upper()
    curso_nome = request.form.get("curso", "").strip()
    classe = request.form.get("classe", "").strip()
    turno = request.form.get("turno", "").strip()

    curso = Curso.query.filter_by(nome=curso_nome).first()
    if codigo:
        turma.codigo = codigo
    if curso:
        turma.curso_id = curso.id
        turma.nome = f"{curso.nome} {classe or turma.classe}"
    if classe:
        turma.classe = classe
    if turno:
        turma.turno = "Manhã" if turno.lower() in ("manha", "manhã") else "Tarde"

    try:
        db.session.commit()
        flash(f"Turma {turma.codigo} actualizada!", "ok")
    except IntegrityError:
        db.session.rollback()
        flash("Já existe outra turma com esse código.", "danger")

    return redirect(url_for("listar_turmas"))


@app.route("/turmas/<int:tid>/alternar", methods=["POST"])
@login_obrigatorio
def alternar_turma(tid):
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para alterar o estado da turma.", "danger")
        return redirect(url_for("listar_turmas"))

    turma = db.session.get(Turma, tid)
    if turma:
        turma.ativo = not turma.ativo
        db.session.commit()
        flash(f"Turma {turma.codigo} {'reactivada' if turma.ativo else 'desactivada'}.", "ok")

    return redirect(url_for("listar_turmas"))


# ==============================================================================
# ROTAS: ALUNOS E REGISTO (CRIAR, LISTAR, EDITAR E DESATIVAR)
# ==============================================================================
@app.route("/alunos", methods=["GET"])
@app.route("/alunos.html", methods=["GET"])
@login_obrigatorio
def listar_alunos():
    termo = request.args.get("q", "").strip().lower()
    filtro_turma = request.args.get("ft", "").strip()
    filtro_estado = request.args.get("fe", "").strip()

    query = Aluno.query
    if filtro_estado == "Inactivo":
        query = query.filter_by(ativo=False)
    elif filtro_estado == "Activo" or not filtro_estado:
        query = query.filter_by(ativo=True)

    if termo:
        query = query.filter(
            (Aluno.nome_completo.ilike(f"%{termo}%"))
            | (Aluno.numero_processo.ilike(f"%{termo}%"))
            | (Aluno.nome_encarregado.ilike(f"%{termo}%"))
        )
    if filtro_turma:
        query = query.join(Turma).filter(Turma.codigo == filtro_turma)

    alunos = query.order_by(Aluno.nome_completo.asc()).all()
    turmas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()

    return render_template(
        "alunos.html",
        alunos=alunos,
        turmas=turmas,
        termo=termo,
        filtro_turma=filtro_turma,
        filtro_estado=filtro_estado,
    )


@app.route("/registo", methods=["GET", "POST"])
@app.route("/registo.html", methods=["GET", "POST"])
@login_obrigatorio
def registar_aluno():
    if request.method == "POST":
        numero_processo = request.form.get("proc", "").strip().upper()
        nome_completo = request.form.get("nome", "").strip()
        data_nascimento_str = request.form.get("nasc", "").strip()
        genero = request.form.get("gen", "").strip().upper()
        turma_id = request.form.get("turma_id", "").strip()
        nome_encarregado = request.form.get("nome_encarregado", "").strip() or "Por registar"
        telefone_encarregado = request.form.get("telefone_encarregado", "").strip() or None

        if not (numero_processo and nome_completo and turma_id):
            flash("Preencha todos os campos obrigatórios (*).", "danger")
            return redirect(url_for("registar_aluno"))

        data_nascimento = None
        if data_nascimento_str:
            try:
                data_nascimento = datetime.strptime(data_nascimento_str, "%Y-%m-%d").date()
            except ValueError:
                pass

        try:
            novo_aluno = Aluno(
                numero_processo=numero_processo,
                nome_completo=nome_completo,
                data_nascimento=data_nascimento,
                genero=genero if genero in ("M", "F") else None,
                turma_id=int(turma_id),
                nome_encarregado=nome_encarregado,
                telefone_encarregado=telefone_encarregado,
                ativo=True,
            )
            db.session.add(novo_aluno)
            db.session.commit()
            flash(f"Aluno {nome_completo} registado com sucesso!", "ok")
            return redirect(url_for("listar_alunos"))
        except IntegrityError:
            db.session.rollback()
            flash(f"O número de processo '{numero_processo}' já existe.", "danger")

    turmas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()
    return render_template("registo.html", turmas=turmas)


@app.route("/alunos/<int:aid>/editar", methods=["POST"])
@login_obrigatorio
def editar_aluno(aid):
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para editar alunos.", "danger")
        return redirect(url_for("listar_alunos"))

    aluno = db.session.get(Aluno, aid)
    if not aluno:
        flash("Aluno não encontrado.", "danger")
        return redirect(url_for("listar_alunos"))

    proc = request.form.get("proc", "").strip().upper()
    nome = request.form.get("nome", "").strip()
    turma_id = request.form.get("turma_id", "").strip()
    genero = request.form.get("gen", "").strip().upper()
    nome_encarregado = request.form.get("nome_encarregado", "").strip()
    telefone_encarregado = request.form.get("telefone_encarregado", "").strip()

    if proc:
        aluno.numero_processo = proc
    if nome:
        aluno.nome_completo = nome
    if turma_id and turma_id.isdigit():
        aluno.turma_id = int(turma_id)
    if genero in ("M", "F"):
        aluno.genero = genero
    aluno.nome_encarregado = nome_encarregado or "Por registar"
    aluno.telefone_encarregado = telefone_encarregado or None

    try:
        db.session.commit()
        flash(f"Dados de {aluno.nome_completo} actualizados!", "ok")
    except IntegrityError:
        db.session.rollback()
        flash("Esse número de processo já pertence a outro aluno.", "danger")

    return redirect(url_for("listar_alunos"))


@app.route("/alunos/<int:aid>/alternar", methods=["POST"])
@login_obrigatorio
def alternar_aluno(aid):
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para alterar o estado do aluno.", "danger")
        return redirect(url_for("listar_alunos"))

    aluno = db.session.get(Aluno, aid)
    if aluno:
        aluno.ativo = not aluno.ativo
        db.session.commit()
        flash(f"Aluno {aluno.nome_completo} {'reactivado' if aluno.ativo else 'desactivado'}.", "ok")

    return redirect(url_for("listar_alunos"))


# ==============================================================================
# ROTAS: ÁREA DO PROFESSOR (Consulta Restrita às Suas Turmas)
# ==============================================================================
@app.route("/professor", methods=["GET"])
@app.route("/professor.html", methods=["GET"])
@login_obrigatorio
def painel_professor():
    u_atual = utilizador_atual()
    turmas_prof = [t for t in u_atual.turmas_lecionadas if t.ativo]

    turma_id = request.args.get("turma_id", "").strip()
    termo = request.args.get("q", "").strip().lower()

    turma_selecionada = None
    if turma_id and turma_id.isdigit():
        turma_selecionada = next((t for t in turmas_prof if t.id == int(turma_id)), None)
    if not turma_selecionada and turmas_prof:
        turma_selecionada = turmas_prof[0]

    alunos_turma = []
    if turma_selecionada:
        alunos_turma = [a for a in turma_selecionada.alunos if a.ativo]
        if termo:
            alunos_turma = [
                a for a in alunos_turma
                if termo in a.nome_completo.lower() or termo in a.numero_processo.lower()
            ]

    total_alunos = sum(len([a for a in t.alunos if a.ativo]) for t in turmas_prof)
    total_ocorrencias = sum(len([oa for oa in a.ocorrencias_associadas if oa.ocorrencia.ativo]) for t in turmas_prof for a in t.alunos if a.ativo)

    return render_template(
        "professor.html",
        turmas=turmas_prof,
        turma_selecionada=turma_selecionada,
        alunos_turma=alunos_turma,
        total_alunos=total_alunos,
        total_ocorrencias=total_ocorrencias,
        termo=termo,
    )


# ==============================================================================
# ROTAS: OCORRÊNCIAS ESCOLARES (Atende RU06, RF03 / Sprint 3 - Relação N:M)
# ==============================================================================
@app.route("/ocorrencias", methods=["GET"])
@app.route("/ocorrencias.html", methods=["GET"])
@login_obrigatorio
def listar_ocorrencias():
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Acesso restrito a Coordenadores e Direcção.", "danger")
        return redirecionar_apos_login(u_atual.perfil)

    termo = request.args.get("q", "").strip().lower()
    filtro_estado = request.args.get("estado", "").strip()
    mostrar_inactivas = request.args.get("inactivas") == "1"

    query = Ocorrencia.query
    if not mostrar_inactivas:
        query = query.filter_by(ativo=True)
    if filtro_estado:
        query = query.filter_by(estado=filtro_estado)
    if termo:
        query = query.filter(
            (Ocorrencia.descricao.ilike(f"%{termo}%"))
            | (Ocorrencia.tipo.ilike(f"%{termo}%"))
        )

    ocorrencias = query.order_by(Ocorrencia.ocorrido_em.desc()).all()
    alunos_ativos = Aluno.query.filter_by(ativo=True).order_by(Aluno.nome_completo.asc()).all()
    turmas_ativas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()

    return render_template(
        "ocorrencias.html",
        ocorrencias=ocorrencias,
        alunos=alunos_ativos,
        turmas=turmas_ativas,
        termo=termo,
        filtro_estado=filtro_estado,
        mostrar_inactivas=mostrar_inactivas,
    )


@app.route("/ocorrencias/nova", methods=["POST"])
@login_obrigatorio
def criar_ocorrencia():
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar ocorrências.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    tipo = request.form.get("tipo", "").strip()
    descricao = request.form.get("descricao", "").strip()
    ocorrido_em_str = request.form.get("ocorrido_em", "").strip()
    alunos_ids = request.form.getlist("alunos_ids")
    papel = request.form.get("papel", "Envolvido").strip()
    observacao = request.form.get("observacao", "").strip()

    if not (tipo and descricao and alunos_ids):
        flash("O tipo, a descrição e pelo menos um aluno envolvido são obrigatórios.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    ocorrido_em = datetime.now(timezone.utc)
    if ocorrido_em_str:
        try:
            ocorrido_em = datetime.strptime(ocorrido_em_str, "%Y-%m-%dT%H:%M")
        except ValueError:
            pass

    try:
        nova_oc = Ocorrencia(
            registado_por_id=u_atual.id,
            tipo=tipo,
            descricao=descricao,
            ocorrido_em=ocorrido_em,
            estado="Aberta",
            ativo=True,
        )
        db.session.add(nova_oc)
        db.session.flush()

        for a_id in alunos_ids:
            if a_id.isdigit():
                assoc = OcorrenciaAluno(
                    ocorrencia_id=nova_oc.id,
                    aluno_id=int(a_id),
                    papel=papel if papel in ("Envolvido", "Testemunha", "Atingido") else "Envolvido",
                    observacao=observacao,
                )
                db.session.add(assoc)

        db.session.commit()
        flash(f"Ocorrência '{tipo}' registada com sucesso associando {len(alunos_ids)} aluno(s)!", "ok")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao registar ocorrência: {e}", "danger")

    return redirect(url_for("listar_ocorrencias"))


@app.route("/ocorrencias/<int:oid>/editar", methods=["POST"])
@login_obrigatorio
def editar_ocorrencia(oid):
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para editar ocorrências.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    oc = db.session.get(Ocorrencia, oid)
    if not oc:
        flash("Ocorrência não encontrada.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    tipo = request.form.get("tipo", "").strip()
    descricao = request.form.get("descricao", "").strip()
    estado = request.form.get("estado", "").strip()
    ocorrido_em_str = request.form.get("ocorrido_em", "").strip()

    if tipo:
        oc.tipo = tipo
    if descricao:
        oc.descricao = descricao
    if estado in ("Aberta", "Em acompanhamento", "Resolvida"):
        oc.estado = estado
    if ocorrido_em_str:
        try:
            oc.ocorrido_em = datetime.strptime(ocorrido_em_str, "%Y-%m-%dT%H:%M")
        except ValueError:
            pass

    db.session.commit()
    flash(f"Ocorrência '{oc.tipo}' actualizada com sucesso!", "ok")
    return redirect(url_for("listar_ocorrencias"))


@app.route("/ocorrencias/<int:oid>/alternar", methods=["POST"])
@login_obrigatorio
def alternar_ocorrencia(oid):
    """Aplica soft delete (ativo=False) na ocorrência preservando auditoria."""
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para alterar o estado da ocorrência.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    oc = db.session.get(Ocorrencia, oid)
    if oc:
        oc.ativo = not oc.ativo
        db.session.commit()
        flash(f"Ocorrência '{oc.tipo}' {'reactivada' if oc.ativo else 'anulada/desactivada'}.", "ok")

    return redirect(url_for("listar_ocorrencias"))


# ==============================================================================
# ROTAS: MEDIDAS DISCIPLINARES APLICADAS (Atende RU08, RF04 / Issue #5)
# ==============================================================================
@app.route("/medidas", methods=["GET"])
@app.route("/medidas.html", methods=["GET"])
@login_obrigatorio
def listar_medidas():
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Acesso restrito a Coordenadores e Direcção.", "danger")
        return redirecionar_apos_login(u_atual.perfil)

    termo = request.args.get("q", "").strip().lower()
    filtro_estado = request.args.get("estado", "").strip()
    filtro_turma = request.args.get("turma", "").strip()

    query = (
        Medida.query
        .join(Ocorrencia, Medida.ocorrencia_id == Ocorrencia.id)
        .join(Aluno, Medida.aluno_id == Aluno.id)
        .join(Turma, Aluno.turma_id == Turma.id)
        .filter(Ocorrencia.ativo == True)
    )

    if filtro_estado:
        query = query.filter(Medida.estado == filtro_estado)
    if filtro_turma:
        query = query.filter(Turma.codigo == filtro_turma)
    if termo:
        query = query.filter(
            (Medida.descricao.ilike(f"%{termo}%"))
            | (Aluno.nome_completo.ilike(f"%{termo}%"))
            | (Aluno.numero_processo.ilike(f"%{termo}%"))
        )

    medidas = query.order_by(Medida.prazo.asc(), Medida.id.desc()).all()
    ocorrencias = Ocorrencia.query.filter_by(ativo=True).order_by(Ocorrencia.ocorrido_em.desc()).all()
    alunos_ativos = Aluno.query.filter_by(ativo=True).order_by(Aluno.nome_completo.asc()).all()
    turmas_ativas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()

    return render_template(
        "medidas.html",
        medidas=medidas,
        ocorrencias=ocorrencias,
        alunos=alunos_ativos,
        turmas=turmas_ativas,
        termo=termo,
        filtro_estado=filtro_estado,
        filtro_turma=filtro_turma,
        hoje=date.today(),
    )


@app.route("/medidas/nova", methods=["POST"])
@login_obrigatorio
def criar_medida():
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar medidas.", "danger")
        return redirect(url_for("listar_medidas"))

    ocorrencia_id = request.form.get("ocorrencia_id", "").strip()
    aluno_id = request.form.get("aluno_id", "").strip()
    descricao = request.form.get("descricao", "").strip()
    prazo_str = request.form.get("prazo", "").strip()
    estado = request.form.get("estado", "Por cumprir").strip()

    estados_validos = ("Por cumprir", "Cumprida", "Em atraso", "Não cumprida")
    if estado not in estados_validos:
        estado = "Por cumprir"

    if not (ocorrencia_id.isdigit() and aluno_id.isdigit() and descricao and prazo_str):
        flash("Preencha todos os campos obrigatórios (*) para registar a medida.", "danger")
        return redirect(url_for("listar_medidas"))

    try:
        prazo = datetime.strptime(prazo_str, "%Y-%m-%d").date()
    except ValueError:
        flash("Formato de prazo inválido.", "danger")
        return redirect(url_for("listar_medidas"))

    ocorrencia = db.session.get(Ocorrencia, int(ocorrencia_id))
    aluno = db.session.get(Aluno, int(aluno_id))
    if not ocorrencia or not ocorrencia.ativo or not aluno:
        flash("Ocorrência ou aluno seleccionado não encontrado.", "danger")
        return redirect(url_for("listar_medidas"))

    try:
        nova_medida = Medida(
            ocorrencia_id=ocorrencia.id,
            aluno_id=aluno.id,
            descricao=descricao,
            prazo=prazo,
            estado=estado,
        )
        db.session.add(nova_medida)

        if ocorrencia.estado == "Aberta":
            ocorrencia.estado = "Em acompanhamento"

        db.session.commit()
        flash(f"Medida registada para {aluno.nome_completo} com sucesso!", "ok")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao guardar medida: {e}", "danger")

    return redirect(url_for("listar_medidas"))


@app.route("/medidas/<int:mid>/estado", methods=["POST"])
@login_obrigatorio
def atualizar_estado_medida(mid):
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para actualizar medidas.", "danger")
        return redirect(url_for("listar_medidas"))

    medida = db.session.get(Medida, mid)
    if not medida:
        flash("Medida não encontrada.", "danger")
        return redirect(url_for("listar_medidas"))

    novo_estado = request.form.get("estado", "").strip()
    if novo_estado not in ("Por cumprir", "Cumprida", "Em atraso", "Não cumprida"):
        flash("Estado inválido indicado.", "danger")
        return redirect(url_for("listar_medidas"))

    medida.estado = novo_estado
    db.session.commit()
    flash(f"Estado da medida de {medida.aluno.nome_completo} actualizado para '{novo_estado}'.", "ok")
    return redirect(url_for("listar_medidas"))


# ==============================================================================
# ROTAS: HISTÓRICO INDIVIDUAL DO ALUNO, CONTACTOS E REUNIÕES (Issue #6)
# ==============================================================================
@app.route("/historico", methods=["GET"])
@app.route("/historico.html", methods=["GET"])
@login_obrigatorio
def ver_historico_aluno():
    u_atual = utilizador_atual()
    aluno_id_param = request.args.get("aluno_id", "").strip()
    proc_param = request.args.get("p", "").strip()

    aluno = None
    if aluno_id_param.isdigit():
        aluno = db.session.get(Aluno, int(aluno_id_param))
    elif proc_param:
        aluno = Aluno.query.filter_by(numero_processo=proc_param).first()

    todos_alunos = Aluno.query.filter_by(ativo=True).order_by(Aluno.nome_completo.asc()).all()
    if not aluno and todos_alunos:
        aluno = todos_alunos[0]

    if not aluno:
        flash("Nenhum aluno disponível para consultar histórico.", "danger")
        return redirect(url_for("listar_alunos"))

    # Ocorrências ativas em que o aluno participou + respetivas medidas
    ocorrencias_assoc = [
        oa for oa in aluno.ocorrencias_associadas
        if oa.ocorrencia and oa.ocorrencia.ativo
    ]
    medidas_aluno = [
        m for m in aluno.medidas
        if m.ocorrencia and m.ocorrencia.ativo
    ]
    medidas_por_cumprir = sum(1 for m in medidas_aluno if m.estado != "Cumprida")

    # Monta linha do tempo unificada por ordem cronológica inversa
    eventos = []

    for oa in ocorrencias_assoc:
        oc = oa.ocorrencia
        medidas_da_oc = [m for m in medidas_aluno if m.ocorrencia_id == oc.id]
        eventos.append({
            "sort_dt": oc.ocorrido_em.replace(tzinfo=None),
            "categoria": "Ocorrência",
            "data_str": oc.ocorrido_em.strftime("%d/%m/%Y %H:%M"),
            "titulo": f"{oc.tipo} ({oa.papel})",
            "badge_txt": oc.estado,
            "badge_cls": "warn" if oc.estado == "Aberta" else ("" if oc.estado == "Resolvida" else "off"),
            "descricao": oc.descricao,
            "observacao": oa.observacao,
            "medidas": medidas_da_oc,
            "autor": oc.registado_por.nome if oc.registado_por else "Sistema",
        })

    for c in aluno.contactos:
        eventos.append({
            "sort_dt": datetime.combine(c.data_contacto, time.min),
            "categoria": "Contacto",
            "data_str": c.data_contacto.strftime("%d/%m/%Y"),
            "titulo": f"Contacto com encarregado ({c.meio})",
            "badge_txt": c.meio,
            "badge_cls": "",
            "descricao": c.resumo,
            "autor": c.registado_por.nome if c.registado_por else "Coordenação",
        })

    for r in aluno.reunioes:
        eventos.append({
            "sort_dt": datetime.combine(r.data_reuniao, r.hora),
            "categoria": "Reunião",
            "data_str": f"{r.data_reuniao.strftime('%d/%m/%Y')} {r.hora.strftime('%H:%M')}",
            "titulo": "Reunião com encarregado de educação",
            "badge_txt": r.estado,
            "badge_cls": "warn" if r.estado == "Agendada" else ("" if r.estado == "Realizada" else "off"),
            "descricao": r.assunto,
            "autor": r.organizado_por.nome if r.organizado_por else "Coordenação",
            "reuniao_id": r.id,
            "reuniao_estado": r.estado,
        })

    eventos.sort(key=lambda item: item["sort_dt"], reverse=True)

    return render_template(
        "historico.html",
        aluno=aluno,
        todos_alunos=todos_alunos,
        total_ocorrencias=len(ocorrencias_assoc),
        medidas_por_cumprir=medidas_por_cumprir,
        eventos=eventos,
    )


@app.route("/historico/<int:aid>/contacto", methods=["POST"])
@login_obrigatorio
def registar_contacto_encarregado(aid):
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para registar contactos com encarregados.", "danger")
        return redirect(url_for("ver_historico_aluno", aluno_id=aid))

    aluno = db.session.get(Aluno, aid)
    if not aluno:
        flash("Aluno não encontrado.", "danger")
        return redirect(url_for("listar_alunos"))

    data_str = request.form.get("cdata", "").strip()
    meio = request.form.get("meio", "").strip()
    resumo = request.form.get("resumo", "").strip()

    if not (data_str and meio in ("Chamada", "Mensagem", "Presencial") and resumo):
        flash("Preencha a data, o meio de contacto e o resumo da conversa.", "danger")
        return redirect(url_for("ver_historico_aluno", aluno_id=aid))

    try:
        data_contacto = datetime.strptime(data_str, "%Y-%m-%d").date()
        novo_contacto = ContactoEncarregado(
            aluno_id=aluno.id,
            registado_por_id=u_atual.id,
            data_contacto=data_contacto,
            meio=meio,
            resumo=resumo,
        )
        db.session.add(novo_contacto)
        db.session.commit()
        flash("Contacto com encarregado registado no histórico!", "ok")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao guardar contacto: {e}", "danger")

    return redirect(url_for("ver_historico_aluno", aluno_id=aid))


@app.route("/historico/<int:aid>/reuniao", methods=["POST"])
@login_obrigatorio
def agendar_reuniao_encarregado(aid):
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para agendar reuniões.", "danger")
        return redirect(url_for("ver_historico_aluno", aluno_id=aid))

    aluno = db.session.get(Aluno, aid)
    if not aluno:
        flash("Aluno não encontrado.", "danger")
        return redirect(url_for("listar_alunos"))

    data_str = request.form.get("rdata", "").strip()
    hora_str = request.form.get("hora", "").strip()
    assunto = request.form.get("assunto", "").strip()

    if not (data_str and hora_str and assunto):
        flash("Preencha a data, a hora e o assunto da reunião.", "danger")
        return redirect(url_for("ver_historico_aluno", aluno_id=aid))

    try:
        data_reuniao = datetime.strptime(data_str, "%Y-%m-%d").date()
        hora_reuniao = datetime.strptime(hora_str, "%H:%M").time()
        nova_reuniao = Reuniao(
            aluno_id=aluno.id,
            organizado_por_id=u_atual.id,
            data_reuniao=data_reuniao,
            hora=hora_reuniao,
            assunto=assunto,
            estado="Agendada",
        )
        db.session.add(nova_reuniao)
        db.session.commit()
        flash("Reunião agendada com sucesso!", "ok")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao agendar reunião: {e}", "danger")

    return redirect(url_for("ver_historico_aluno", aluno_id=aid))


@app.route("/reunioes/<int:rid>/estado", methods=["POST"])
@login_obrigatorio
def atualizar_estado_reuniao(rid):
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Sem permissão para actualizar reuniões.", "danger")
        return redirect(url_for("listar_alunos"))

    reuniao = db.session.get(Reuniao, rid)
    if not reuniao:
        flash("Reunião não encontrada.", "danger")
        return redirect(url_for("listar_alunos"))

    novo_estado = request.form.get("estado", "").strip()
    if novo_estado in ("Agendada", "Realizada", "Cancelada"):
        reuniao.estado = novo_estado
        db.session.commit()
        flash(f"Estado da reunião actualizado para '{novo_estado}'.", "ok")

    return redirect(url_for("ver_historico_aluno", aluno_id=reuniao.aluno_id))


# ==============================================================================
# ROTAS: RELATÓRIOS REAIS (Sprint 5 - Ligado ao PostgreSQL/Neon)
# ==============================================================================
@app.route("/relatorios", methods=["GET"])
@app.route("/relatorios.html", methods=["GET"])
@login_obrigatorio
def preview_relatorios():
    u_atual = utilizador_atual()
    if u_atual.perfil not in ("direcao", "coordenador"):
        flash("Acesso restrito a Coordenadores e Direcção.", "danger")
        return redirecionar_apos_login(u_atual.perfil)

    turma_cod = request.args.get("turma", "").strip()
    estado_oc = request.args.get("estado", "").strip()
    periodo = request.args.get("periodo", "").strip()  # 't1', 't2', 't3' ou vazio

    q_oc = Ocorrencia.query.filter_by(ativo=True)
    if estado_oc:
        q_oc = q_oc.filter(Ocorrencia.estado == estado_oc)

    if periodo in ("t1", "t2", "t3"):
        ano_ref = date.today().year
        intervalos = {
            "t1": (datetime(ano_ref, 1, 1), datetime(ano_ref, 4, 30, 23, 59, 59)),
            "t2": (datetime(ano_ref, 5, 1), datetime(ano_ref, 8, 31, 23, 59, 59)),
            "t3": (datetime(ano_ref, 9, 1), datetime(ano_ref, 12, 31, 23, 59, 59)),
        }
        ini, fim = intervalos[periodo]
        q_oc = q_oc.filter(Ocorrencia.ocorrido_em >= ini, Ocorrencia.ocorrido_em <= fim)

    if turma_cod:
        q_oc = (
            q_oc.join(OcorrenciaAluno, OcorrenciaAluno.ocorrencia_id == Ocorrencia.id)
            .join(Aluno, OcorrenciaAluno.aluno_id == Aluno.id)
            .join(Turma, Aluno.turma_id == Turma.id)
            .filter(Turma.codigo == turma_cod)
            .distinct()
        )

    ocorrencias = q_oc.order_by(Ocorrencia.ocorrido_em.desc()).all()
    ids_oc = [o.id for o in ocorrencias]

    medidas = (
        Medida.query.filter(Medida.ocorrencia_id.in_(ids_oc)).all()
        if ids_oc else []
    )

    turmas = Turma.query.filter_by(ativo=True).order_by(Turma.codigo.asc()).all()
    total_alunos_ativos = Aluno.query.filter_by(ativo=True).count()

    por_tipo = {}
    for oc in ocorrencias:
        por_tipo[oc.tipo] = por_tipo.get(oc.tipo, 0) + 1

    resumo_medidas = {
        "total": len(medidas),
        "cumpridas": sum(1 for m in medidas if m.estado == "Cumprida"),
        "por_cumprir": sum(1 for m in medidas if m.estado == "Por cumprir"),
        "em_atraso": sum(1 for m in medidas if m.estado == "Em atraso"),
        "nao_cumpridas": sum(1 for m in medidas if m.estado == "Não cumprida"),
    }

    return render_template(
        "relatorios.html",
        ocorrencias=ocorrencias,
        total_ocorrencias=len(ocorrencias),
        total_alunos_ativos=total_alunos_ativos,
        por_tipo=por_tipo,
        resumo_medidas=resumo_medidas,
        turmas=turmas,
        filtro_turma=turma_cod,
        filtro_estado=estado_oc,
        filtro_periodo=periodo,
    )

# ==============================================================================
# ROTAS: AO LECTIVO (Sprint 5 - Ligado ao PostgreSQL/Neon)
# ==============================================================================

@app.route("/ano", methods=["GET"])
@app.route("/ano.html", methods=["GET"])
@login_obrigatorio
def gestao_ano_letivo():
    u_atual = utilizador_atual()
    if u_atual.perfil != "direcao":
        flash("Acesso reservado exclusivamente à Direcção.", "danger")
        return redirecionar_apos_login(u_atual.perfil)

    turmas = Turma.query.order_by(Turma.ano_letivo.desc(), Turma.codigo.asc()).all()
    anos_letivos = sorted({t.ano_letivo for t in turmas if t.ano_letivo}, reverse=True)
    if not anos_letivos:
        anos_letivos = ["2026/2027"]

    ano_selecionado = request.args.get("ano", "").strip() or anos_letivos[0]
    turmas_ano = [t for t in turmas if t.ano_letivo == ano_selecionado]
    coordenadores = Utilizador.query.filter_by(perfil="coordenador", ativo=True).order_by(Utilizador.nome.asc()).all()

    return render_template(
        "ano.html",
        anos_letivos=anos_letivos,
        ano_selecionado=ano_selecionado,
        turmas_ano=turmas_ano,
        coordenadores=coordenadores,
    )

# ==============================================================================
# BLOCO DE EXECUÇÃO LOCAL E CRIAÇÃO AUTOMÁTICA DAS TABELAS
# ==============================================================================
if __name__ == "__main__":
    with app.app_context():
        print("A sincronizar tabelas com a nuvem (Neon)...")
        db.create_all()
        inicializar_dados_academicos()
        print("Tabelas sincronizadas e seeds criados com sucesso!")

    app.run(debug=True)
