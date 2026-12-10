"""Traduz entre o model do ORM e a entidade de domínio."""

from apps.pessoas.domain.entidades import Empregado, SituacaoEmpregado
from apps.pessoas.infrastructure.models import EmpregadoModel
from shared.domain.documentos import CPF


class EmpregadoRepository:
    def salvar(self, e: Empregado) -> Empregado:
        obj, _ = EmpregadoModel.objects.update_or_create(
            pk=e.id,
            defaults={
                "nome": e.nome,
                "cpf": e.cpf.numero,
                "cargo": e.cargo,
                "salario": e.salario,
                "jornada_semanal_horas": e.jornada_semanal_horas,
                "data_inicio": e.data_inicio,
                "celular": e.celular,
                "situacao": e.situacao.value,
            },
        )
        e.id = obj.pk
        return e

    def obter(self, empregado_id: int) -> Empregado:
        return self._para_dominio(EmpregadoModel.objects.get(pk=empregado_id))

    def listar(self) -> list[Empregado]:
        return [self._para_dominio(o) for o in EmpregadoModel.objects.order_by("nome")]

    def contar_ativos(self) -> int:
        return EmpregadoModel.objects.exclude(situacao=SituacaoEmpregado.DESLIGADO).count()

    @staticmethod
    def _para_dominio(o: EmpregadoModel) -> Empregado:
        return Empregado(
            id=o.pk,
            nome=o.nome,
            cpf=CPF(o.cpf),
            cargo=o.cargo,
            salario=o.salario,
            jornada_semanal_horas=o.jornada_semanal_horas,
            data_inicio=o.data_inicio,
            celular=o.celular,
            situacao=SituacaoEmpregado(o.situacao),
        )
