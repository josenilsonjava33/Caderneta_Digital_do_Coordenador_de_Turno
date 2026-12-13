import os
from datetime import datetime, timezone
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
app = Flask(__name__)

# Chave secreta para assinatura dos cookies de sessão
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave_secreta_caderneta_2026")

# Conexão com a base de dados PostgreSQL (Neon)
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
            flash("Inicie sessão para aceder a esta funcionalidade.", "warning")
            return redirect(url_for("login"))
        return funcao(*args, **kwargs)
    return verificar


# ==============================================================================
# MODELO RELACIONAL (PostgreSQL - Caderneta Digital)
# ==============================================================================

# 1. UTILIZADORES E CONTROLO DE ACESSO (RBAC)
class Utilizador(db.Model):
    __tablename__ = "utilizadores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    identificador = db.Column(db.String(100), unique=True, nullable=False, index=True)
    palavra_passe_hash = db.Column(db.Text, nullable=False)
    perfil = db.Column(db.String(30), nullable=False)  # 'direcao', 'coordenador', 'professor_funcionario'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    ultimo_login = db.Column(db.DateTime, nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Ocorrências registadas por este utilizador
    ocorrencias_registadas = db.relationship("Ocorrencia", backref="registado_por", lazy=True)

    def definir_senha(self, senha_limpa):
        self.palavra_passe_hash = generate_password_hash(senha_limpa)

    def verificar_senha(self, senha_limpa):
        return check_password_hash(self.palavra_passe_hash, senha_limpa)


# 2. CURSOS TÉCNICOS
class Curso(db.Model):
    __tablename__ = "cursos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)  # Ex.: 'INFO', 'ELEC'
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    turmas = db.relationship("Turma", backref="curso", lazy=True, passive_deletes=False)


# 3. TURMAS
class Turma(db.Model):
    __tablename__ = "turmas"

    id = db.Column(db.Integer, primary_key=True)
    curso_id = db.Column(db.Integer, db.ForeignKey("cursos.id", ondelete="RESTRICT"), nullable=False)
    codigo = db.Column(db.String(30), unique=True, nullable=False)  # Ex.: 'INF-10A-M'
    nome = db.Column(db.String(100), nullable=False)
    classe = db.Column(db.String(10), nullable=False)  # '10.ª', '11.ª', '12.ª', '13.ª'
    turno = db.Column(db.String(20), nullable=False)   # 'Manhã', 'Tarde'
    ano_letivo = db.Column(db.String(15), nullable=False)  # '2026/2027'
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
    genero = db.Column(db.String(1), nullable=True)  # 'M', 'F'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relacionamento com as ocorrências através da entidade associativa
    ocorrencias_associadas = db.relationship("OcorrenciaAluno", backref="aluno", cascade="all, delete-orphan", lazy=True)


# 5. OCORRÊNCIAS DISCIPLINARES (Atende RU06, RF03 / MVP)
class Ocorrencia(db.Model):
    __tablename__ = "ocorrencias"

    id = db.Column(db.Integer, primary_key=True)
    registado_por_id = db.Column(db.Integer, db.ForeignKey("utilizadores.id", ondelete="RESTRICT"), nullable=False)
    tipo = db.Column(db.String(60), nullable=False)  # Ex.: 'Atraso', 'Conflito', 'Indisciplina', 'Elogio'
    descricao = db.Column(db.Text, nullable=False)
    ocorrido_em = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    estado = db.Column(db.String(30), nullable=False, default="Aberta")  # 'Aberta', 'Em acompanhamento', 'Resolvida'
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relacionamento 1:N com a tabela associativa de alunos envolvidos
    alunos_envolvidos = db.relationship("OcorrenciaAluno", backref="ocorrencia", cascade="all, delete-orphan", lazy=True)


# 6. TABELA ASSOCIATIVA NORMALIZADA: Ocorrências x Alunos (Relação N:M - 1FN e 2FN)
class OcorrenciaAluno(db.Model):
    __tablename__ = "ocorrencia_alunos"

    ocorrencia_id = db.Column(db.Integer, db.ForeignKey("ocorrencias.id", ondelete="CASCADE"), primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey("alunos.id", ondelete="RESTRICT"), primary_key=True)
    papel = db.Column(db.String(30), nullable=False, default="Envolvido")  # 'Envolvido', 'Testemunha', 'Atingido'
    observacao = db.Column(db.Text, nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


# ==============================================================================
# INICIALIZAÇÃO DE DADOS (SEEDS)
# ==============================================================================
def inicializar_dados_academicos():
    """Cria o utilizador de topo da Direção e os cursos base se não existirem."""
    try:
        dir_existente = Utilizador.query.filter_by(identificador="direcao@isptec.co.ao").first()
        if not dir_existente:
            diretor = Utilizador(
                nome="Direção Pedagógica",
                identificador="direcao@isptec.co.ao",
                perfil="direcao",
                ativo=True,
            )
            diretor.definir_senha("Direcao2026!")
            db.session.add(diretor)
            print("Conta da Direção criada: direcao@isptec.co.ao")

        coord_existente = Utilizador.query.filter_by(identificador="coord.manha@isptec.co.ao").first()
        if not coord_existente:
            coord = Utilizador(
                nome="Coordenador Turno Manhã",
                identificador="coord.manha@isptec.co.ao",
                perfil="coordenador",
                ativo=True,
            )
            coord.definir_senha("Coord2026!")
            db.session.add(coord)
            print("Conta do Coordenador criada: coord.manha@isptec.co.ao")

        if Curso.query.count() == 0:
            cursos_iniciais = [
                Curso(codigo="INFO", nome="Técnico de Informática", descricao="Desenvolvimento e Redes"),
                Curso(codigo="ELEC", nome="Técnico de Eletricidade", descricao="Instalações e Automação"),
                Curso(codigo="MEC", nome="Técnico de Mecânica", descricao="Manutenção e Maquinação"),
            ]
            db.session.bulk_save_objects(cursos_iniciais)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro ao inicializar dados: {e}")


# ==============================================================================
# ROTAS: AUTENTICAÇÃO E SESSÃO
# ==============================================================================
@app.route("/")
def index():
    if "utilizador_id" in session:
        return redirecionar_por_perfil(session.get("utilizador_perfil"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if "utilizador_id" in session:
        return redirecionar_por_perfil(session.get("utilizador_perfil"))

    if request.method == "POST":
        identificador = request.form.get("identificador", "").strip().lower()
        palavra_passe = request.form.get("palavra_passe", "")

        if not identificador or not palavra_passe:
            flash("Preencha o identificador e a palavra-passe.", "danger")
            return render_template("login.html")

        utilizador = Utilizador.query.filter_by(identificador=identificador, ativo=True).first()

        if utilizador is None or not utilizador.verificar_senha(palavra_passe):
            flash("Identificador ou palavra-passe incorretos.", "danger")
            return render_template("login.html")

        session.clear()
        session["utilizador_id"] = utilizador.id
        session["utilizador_nome"] = utilizador.nome
        session["utilizador_perfil"] = utilizador.perfil

        utilizador.ultimo_login = datetime.now(timezone.utc)
        db.session.commit()

        flash(f"Bem-vindo, {utilizador.nome}!", "success")
        return redirecionar_por_perfil(utilizador.perfil)

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Sessão terminada com sucesso.", "info")
    return redirect(url_for("login"))


def redirecionar_por_perfil(perfil):
    """Encaminha o utilizador para o painel correspondente ao seu perfil."""
    if perfil == "direcao":
        return redirect(url_for("painel_direcao"))
    elif perfil == "coordenador":
        return redirect(url_for("painel_coordenador"))
    return redirect(url_for("painel_consulta"))


# ==============================================================================
# ROTAS: PAINÉIS PRINCIPAIS
# ==============================================================================
@app.route("/painel/direcao")
@login_obrigatorio
def painel_direcao():
    utilizador = utilizador_atual()
    if utilizador.perfil != "direcao":
        flash("Acesso reservado exclusivamente à Direção.", "danger")
        return redirecionar_por_perfil(utilizador.perfil)

    total_alunos = Aluno.query.filter_by(ativo=True).count()
    total_turmas = Turma.query.filter_by(ativo=True).count()
    total_cursos = Curso.query.filter_by(ativo=True).count()
    total_ocorrencias = Ocorrencia.query.count()

    return render_template(
        "painel_direcao.html",
        utilizador=utilizador,
        total_alunos=total_alunos,
        total_turmas=total_turmas,
        total_cursos=total_cursos,
        total_ocorrencias=total_ocorrencias,
    )


@app.route("/painel/coordenador")
@login_obrigatorio
def painel_coordenador():
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("coordenador", "direcao"):
        flash("Acesso não autorizado.", "danger")
        return redirecionar_por_perfil(utilizador.perfil)

    turmas = Turma.query.filter_by(ativo=True).all()
    alunos_recentes = Aluno.query.filter_by(ativo=True).order_by(Aluno.id.desc()).limit(10).all()
    ocorrencias_recentes = Ocorrencia.query.order_by(Ocorrencia.ocorrido_em.desc()).limit(5).all()

    return render_template(
        "painel_coordenador.html",
        utilizador=utilizador,
        turmas=turmas,
        alunos=alunos_recentes,
        ocorrencias=ocorrencias_recentes,
    )


# ==============================================================================
# ROTAS: GESTÃO DE TURMAS (Atende RU03 / RF02 / Issue #3)
# ==============================================================================
@app.route("/turmas", methods=["GET"])
@login_obrigatorio
def listar_turmas():
    filtro_turno = request.args.get("turno", "").strip()
    filtro_curso = request.args.get("curso_id", "").strip()

    query = Turma.query.filter_by(ativo=True)
    if filtro_turno:
        query = query.filter(Turma.turno.ilike(filtro_turno))
    if filtro_curso and filtro_curso.isdigit():
        query = query.filter_by(curso_id=int(filtro_curso))

    turmas = query.order_by(Turma.codigo.asc()).all()
    cursos = Curso.query.filter_by(ativo=True).all()

    return render_template("turmas.html", turmas=turmas, cursos=cursos)


@app.route("/turmas/nova", methods=["POST"])
@login_obrigatorio
def criar_turma():
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar turmas.", "danger")
        return redirect(url_for("listar_turmas"))

    curso_id = request.form.get("curso_id", "").strip()
    codigo = request.form.get("codigo", "").strip().upper()
    nome = request.form.get("nome", "").strip()
    classe = request.form.get("classe", "").strip()
    turno = request.form.get("turno", "").strip()
    ano_letivo = request.form.get("ano_letivo", "").strip()

    if not (curso_id and codigo and nome and classe and turno and ano_letivo):
        flash("Todos os campos da turma são obrigatórios.", "danger")
        return redirect(url_for("listar_turmas"))

    # Normalização de turno
    if turno.lower() in ("manha", "manhã"):
        turno = "Manhã"
    elif turno.lower() == "tarde":
        turno = "Tarde"

    try:
        nova_turma = Turma(
            curso_id=int(curso_id),
            codigo=codigo,
            nome=nome,
            classe=classe,
            turno=turno,
            ano_letivo=ano_letivo,
            ativo=True,
        )
        db.session.add(nova_turma)
        db.session.commit()
        flash(f"Turma {codigo} criada com sucesso!", "success")
    except IntegrityError:
        db.session.rollback()
        flash("Já existe uma turma com este código.", "warning")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao criar turma: {e}", "danger")

    return redirect(url_for("listar_turmas"))


# ==============================================================================
# ROTAS: GESTÃO DE ALUNOS (Atende RU04 / RF02 / Issue #3)
# ==============================================================================
@app.route("/alunos", methods=["GET"])
@login_obrigatorio
def listar_alunos():
    termo = request.args.get("pesquisa", "").strip().lower()
    turma_id = request.args.get("turma_id", "").strip()

    query = Aluno.query.filter_by(ativo=True)
    if termo:
        query = query.filter(
            (Aluno.nome_completo.ilike(f"%{termo}%"))
            | (Aluno.numero_processo.ilike(f"%{termo}%"))
        )
    if turma_id and turma_id.isdigit():
        query = query.filter_by(turma_id=int(turma_id))

    alunos = query.order_by(Aluno.nome_completo.asc()).all()
    turmas = Turma.query.filter_by(ativo=True).all()

    return render_template("alunos.html", alunos=alunos, turmas=turmas)


@app.route("/alunos/novo", methods=["POST"])
@login_obrigatorio
def cadastrar_aluno():
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar alunos.", "danger")
        return redirect(url_for("listar_alunos"))

    turma_id = request.form.get("turma_id", "").strip()
    numero_processo = request.form.get("numero_processo", "").strip().upper()
    nome_completo = request.form.get("nome_completo", "").strip()
    data_nascimento_str = request.form.get("data_nascimento", "").strip()
    genero = request.form.get("genero", "").strip().upper()

    if not (turma_id and numero_processo and nome_completo):
        flash("Preencha todos os campos obrigatórios do aluno.", "danger")
        return redirect(url_for("listar_alunos"))

    data_nascimento = None
    if data_nascimento_str:
        try:
            data_nascimento = datetime.strptime(data_nascimento_str, "%Y-%m-%d").date()
        except ValueError:
            pass

    try:
        novo_aluno = Aluno(
            turma_id=int(turma_id),
            numero_processo=numero_processo,
            nome_completo=nome_completo,
            data_nascimento=data_nascimento,
            genero=genero if genero in ("M", "F") else None,
            ativo=True,
        )
        db.session.add(novo_aluno)
        db.session.commit()
        flash(f"Aluno {nome_completo} registado com sucesso!", "success")
    except IntegrityError:
        db.session.rollback()
        flash(f"O número de processo '{numero_processo}' já está atribuído a outro aluno.", "warning")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao registar aluno: {e}", "danger")

    return redirect(url_for("listar_alunos"))


# ==============================================================================
# EDIÇÃO E GESTÃO DE ALUNOS (Atende plenamente aos critérios da Issue #3)
# ==============================================================================
@app.route("/alunos/<int:aluno_id>/editar", methods=["POST"])
@login_obrigatorio
def editar_aluno(aluno_id):
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para editar dados de alunos.", "danger")
        return redirect(url_for("listar_alunos"))

    aluno = db.session.get(Aluno, aluno_id)
    if not aluno:
        flash("Aluno não encontrado.", "danger")
        return redirect(url_for("listar_alunos"))

    nome_completo = request.form.get("nome_completo", "").strip()
    turma_id = request.form.get("turma_id", "").strip()

    if nome_completo:
        aluno.nome_completo = nome_completo
    if turma_id and turma_id.isdigit():
        aluno.turma_id = int(turma_id)

    db.session.commit()
    flash(f"Dados do aluno {aluno.nome_completo} atualizados com sucesso!", "success")
    return redirect(url_for("listar_alunos"))


@app.route("/alunos/<int:aluno_id>/desativar", methods=["POST"])
@login_obrigatorio
def desativar_aluno(aluno_id):
    """Aplica soft delete (ativo=False) sem quebrar o histórico escolar."""
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para desativar alunos.", "danger")
        return redirect(url_for("listar_alunos"))

    aluno = db.session.get(Aluno, aluno_id)
    if aluno:
        aluno.ativo = False
        db.session.commit()
        flash(f"Aluno {aluno.nome_completo} desativado da turma com sucesso.", "info")
    return redirect(url_for("listar_alunos"))


# ==============================================================================
# ROTAS: REGISTO E GESTÃO DE OCORRÊNCIAS (Atende RU06, RF03 / Issue #4 - N:M)
# ==============================================================================
@app.route("/ocorrencias", methods=["GET"])
@login_obrigatorio
def listar_ocorrencias():
    ocorrencias = Ocorrencia.query.order_by(Ocorrencia.ocorrido_em.desc()).all()
    alunos_disponiveis = Aluno.query.filter_by(ativo=True).order_by(Aluno.nome_completo.asc()).all()
    return render_template("ocorrencias.html", ocorrencias=ocorrencias, alunos=alunos_disponiveis)


@app.route("/ocorrencias/nova", methods=["POST"])
@login_obrigatorio
def criar_ocorrencia():
    utilizador = utilizador_atual()
    if utilizador.perfil not in ("direcao", "coordenador"):
        flash("Não tem permissão para registar ocorrências disciplinares.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    tipo = request.form.get("tipo", "Indisciplina").strip()
    descricao = request.form.get("descricao", "").strip()
    ocorrido_em_str = request.form.get("ocorrido_em", "").strip()
    alunos_ids = request.form.getlist("alunos_ids")  # Lista de IDs de alunos envolvidos (N:M)
    papel = request.form.get("papel", "Envolvido").strip()
    observacao = request.form.get("observacao", "").strip()

    if not (tipo and descricao and alunos_ids):
        flash("O tipo de ocorrência, o relato detalhado e pelo menos um aluno associado são obrigatórios.", "danger")
        return redirect(url_for("listar_ocorrencias"))

    ocorrido_em = datetime.now(timezone.utc)
    if ocorrido_em_str:
        try:
            ocorrido_em = datetime.strptime(ocorrido_em_str, "%Y-%m-%dT%H:%M")
        except ValueError:
            pass

    try:
        nova_ocorrencia = Ocorrencia(
            registado_por_id=utilizador.id,
            tipo=tipo,
            descricao=descricao,
            ocorrido_em=ocorrido_em,
            estado="Aberta",
        )
        db.session.add(nova_ocorrencia)
        db.session.flush()  # Gera o id da ocorrência antes de associar os alunos

        # Regista a relação N:M com o papel específico do aluno (Envolvido, Testemunha, Atingido)
        for a_id in alunos_ids:
            if a_id.isdigit():
                associacao = OcorrenciaAluno(
                    ocorrencia_id=nova_ocorrencia.id,
                    aluno_id=int(a_id),
                    papel=papel if papel in ("Envolvido", "Testemunha", "Atingido") else "Envolvido",
                    observacao=observacao,
                )
                db.session.add(associacao)

        db.session.commit()
        flash(f"Ocorrência de {tipo} registada com sucesso associando {len(alunos_ids)} aluno(s)!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao registar ocorrência: {e}", "danger")

    return redirect(url_for("listar_ocorrencias"))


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