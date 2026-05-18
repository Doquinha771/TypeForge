# TypeForge

TypeForge e uma ferramenta local para digitar automaticamente textos em outra janela, com suporte a caracteres Unicode e controle simples de velocidade.

## Recursos

- Interface web minimalista em `http://127.0.0.1:5000`
- Digitacao por `pynput`, incluindo caracteres Unicode
- Delay de 5 segundos para focar a janela de destino
- Interrupcao de emergencia ao mover o mouse para o canto superior esquerdo
- Execucao local, sem enviar o texto para servicos externos

## Instalar

Baixe a versao mais recente em:

https://github.com/Doquinha771/TypeForge/releases/latest

Depois instale o arquivo `.whl` baixado:

```powershell
python -m pip install typeforge-1.0.1-py3-none-any.whl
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

## Licenca

MIT.
