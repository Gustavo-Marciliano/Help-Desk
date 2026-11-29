
from app.models.usuario import Usuario
from app.schemas.chamado import ChamadoCriacao
from app.services.chamados import criar_chamado, listar_chamados
from app.constants.chamados import ABERTO, MEDIA


def test_criar_chamado(db):
    usuario = Usuario(
        nome="Usuario Teste",
        email="teste@exemplo.com",
        senha="hash_teste"
    )

    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    dados = ChamadoCriacao(
        titulo="Computador não liga",
        descricao="O computador não liga ao pressionar o botão."
    )

    chamado = criar_chamado(
        db=db,
        dados=dados,
        id_usuario=usuario.id
    )

    assert chamado.id is not None
    assert chamado.titulo == dados.titulo
    assert chamado.id_usuario == usuario.id
    assert chamado.status == ABERTO
    assert chamado.prioridade == MEDIA

def test_listar_chamados_por_usuario(db):
    
    usuario = Usuario(
        nome="Usuario Teste",
        email="teste@exemplo.com",
        senha="hash_teste"
    )
    usuario2 = Usuario(
        nome="Usuario Teste 2",
        email="teste2@exemplo.com",
        senha="hash_teste"
    )

    db.add_all([usuario, usuario2])
    db.commit()
    db.refresh(usuario)
    db.refresh(usuario2)

    dados = ChamadoCriacao(
        titulo="Computador não liga",
        descricao="O computador não liga ao pressionar o botão."
    )
    dados2 = ChamadoCriacao(
        titulo="Computador liga com tela preta",
        descricao="O computador liga mas está ocorrendo tela preta."
    )

    chamado = criar_chamado(
        db=db,
        dados=dados,
        id_usuario=usuario.id
    )
    chamado2 = criar_chamado(
        db=db,
        dados=dados2,
        id_usuario=usuario.id
    )
    chamado3 = criar_chamado(
        db=db,
        dados=dados2,
        id_usuario=usuario2.id
    )

    chamados = listar_chamados(
        db=db,
        id_usuario=usuario.id
    )

    assert len(chamados) == 2

    for chamado in chamados:
        assert chamado.id_usuario == usuario.id
        
    for chamado in chamados:
        assert chamado.id_usuario != usuario2.id