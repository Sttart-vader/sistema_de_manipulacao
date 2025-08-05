from models import Conta, engine, Bancos, Status,Historico, Tipos, date
from sqlmodel import Session, select


def criar_conta(conta: Conta):
    with Session(engine) as session:
        statement = select(Conta).where(Conta.banco ==conta.banco)
        results = session.exec(statement).all()
        print(results)

        if results:
            print('Já existe uma conta neste banco!')
            return
        session.add(conta)
        session.commit()
        return conta

def listar_contas():
    with Session(engine) as session:
        statement = select(Conta)
        results = session.exec(statement).all()
        return(results)

def desativar_conta(id):
    with Session(engine) as session:
        statement = select(Conta).where(Conta.id==id)
        conta = session.exec(statement).first()
        if conta.valor > 0:
            raise ValueError("Essa conta aida possui saldo.")
        conta.status = Status.INATIVO
        session.commit()

def transferir_saldo(id_conta_saida,id_conta_entrada,valor):
    with Session(engine) as session:
        statement = select(Conta).where(Conta.id == id_conta_saida)
        conta_saida = session.exec(statement).first()
        if conta_saida.valor <valor:
            raise ValueError('Saldo insuficiente')
        statement = select(Conta).where(Conta.id == id_conta_entrada)
        conta_entrada = session.exec(statement).first()

        conta_saida.valor -= valor
        conta_entrada.valor += valor
        session.commit()

def movimentar_dinheiro(historico: Historico):
    with Session(engine) as session:
        statement = select(Conta).where(Conta.id==historico.conta_id)
        conta = session.exec(statement).first()

        if historico.tipo == Tipos.ENTRADA:
            conta.valor += historico.valor
        else:
            if conta.valor < historico.valor:
                raise ValueError("Saldo insuficiente")
            conta.valor -= historico.valor
        session.add(historico)
        session.commit()
        return historico

#conta = Conta(valor=5, banco= Bancos.NUBANK)

#criar_conta(conta)

historico = Historico(conta_id=1, tipo=Tipos.ENTRADA,valor = 10, data= date.today())
movimentar_dinheiro(historico)


