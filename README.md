# Scripts de Suporte em Python

Automações simples que uso (e estudo) para tarefas reais de suporte técnico.
Cada script tem um objetivo claro, roda com Python 3 e não precisa de
bibliotecas externas.

| Script | O que faz |
|---|---|
| `info_sistema.py` | Mostra informações do sistema: SO, processador, memória e disco |
| `teste_conectividade.py` | Testa se um host responde na rede (ping via socket) |
| `organizar_downloads.py` | Organiza arquivos de uma pasta por extensão |

## Como rodar

```bash
python info_sistema.py
python teste_conectividade.py 8.8.8.8
python organizar_downloads.py ~/Downloads
```

Feito por Willian Hideki Martinez, como parte dos estudos de Python de 2027.
