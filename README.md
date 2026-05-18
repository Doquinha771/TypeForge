# TypeForge

TypeForge e uma ferramenta local para digitar automaticamente textos em outra janela, com suporte a caracteres Unicode e controle simples de velocidade.

## Recursos

- Interface web minimalista em `http://127.0.0.1:5000`
- Digitacao por `pynput`, incluindo caracteres Unicode
- Delay de 5 segundos para focar a janela de destino
- Interrupcao de emergencia ao mover o mouse para o canto superior esquerdo
- Execucao local, sem enviar o texto para servicos externos

## Instalar

```powershell
python -m pip install .
```

## Usar

```powershell
typeforge
```

Tambem e possivel executar o launcher legado:

```powershell
python TypeForge.py
```

Abra `http://127.0.0.1:5000`, cole o texto, escolha a velocidade e clique em `Iniciar`.

## Desenvolvimento

```powershell
python -m pip install -e .
python -m compileall TypeForge.py typeforge
```

Para gerar os artefatos de pacote:

```powershell
python -m pip install build
python -m build
```

## Publicacao sugerida

1. Atualize `SEU-USUARIO` em `pyproject.toml`.
2. Crie o repositorio no GitHub.
3. Envie a branch principal.
4. Crie uma tag, por exemplo `v1.0.0`.
5. Publique os arquivos de `dist/` como assets da release.

## Licenca

MIT.
