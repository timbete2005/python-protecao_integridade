"""
Monitor de Integridade de Arquivos (FIM - File Integrity Monitoring) defensivo.
Gera hashes SHA-256 de referência para uma pasta segura e detecta alterações,
remoções ou novos arquivos não autorizados.
"""

import hashlib
import json
from pathlib import Path


def calcular_sha256(caminho: Path) -> str:
    """Calcula o hash SHA-256 de um arquivo em blocos."""
    sha256 = hashlib.sha256()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(8192), b""):
            sha256.update(bloco)
    return sha256.hexdigest()


def gerar_baseline(diretorio: Path, arquivo_baseline: Path) -> dict[str, str]:
    """Cria o registro inicial de integridade para todos os arquivos do diretório."""
    baseline: dict[str, str] = {}
    for item in sorted(diretorio.rglob("*")):
        if item.is_file() and item.resolve() != arquivo_baseline.resolve():
            relativo = str(item.relative_to(diretorio))
            baseline[relativo] = calcular_sha256(item)

    arquivo_baseline.write_text(json.dumps(baseline, indent=2, ensure_ascii=False), encoding="utf-8")
    return baseline


def verificar_integridade(diretorio: Path, arquivo_baseline: Path) -> dict[str, list[str]]:
    """Compara o estado atual do diretório com a baseline registrada."""
    esperado: dict[str, str] = json.loads(arquivo_baseline.read_text(encoding="utf-8"))
    atual: dict[str, str] = {}
    for item in sorted(diretorio.rglob("*")):
        if item.is_file() and item.resolve() != arquivo_baseline.resolve():
            atual[str(item.relative_to(diretorio))] = calcular_sha256(item)

    alterados = [nome for nome in esperado if nome in atual and esperado[nome] != atual[nome]]
    removidos = [nome for nome in esperado if nome not in atual]
    adicionados = [nome for nome in atual if nome not in esperado]

    return {
        "alterados": alterados,
        "removidos": removidos,
        "adicionados": adicionados,
    }


def main() -> None:
    base = Path(__file__).parent / "dados_protegidos"
    base.mkdir(exist_ok=True)
    baseline_path = Path(__file__).parent / "baseline_integridade.json"

    amostra = base / "relatorio_financeiro.txt"
    amostra.write_text("Registro corporativo protegido - versao original.\n", encoding="utf-8")

    gerar_baseline(base, baseline_path)
    print("1. Baseline gerada. Verificando integridade inicial:")
    print("  ", verificar_integridade(base, baseline_path))

    # Simula uma modificação inesperada para demonstrar a detecção defensiva
    amostra.write_text("Conteudo alterado inesperadamente!\n", encoding="utf-8")
    print("2. Verificacao apos modificacao nao autorizada:")
    print("  ", verificar_integridade(base, baseline_path))

    # Restaura o estado original ao final da demonstração
    amostra.write_text("Registro corporativo protegido - versao original.\n", encoding="utf-8")
    gerar_baseline(base, baseline_path)


if __name__ == "__main__":
    main()
