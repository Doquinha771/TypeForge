# TypeForge

TypeForge e um script local para automatizar a digitacao de textos em janelas, campos e aplicativos onde colar conteudo pode falhar, ser bloqueado ou perder caracteres especiais.

Ele abre uma interface web simples em `http://127.0.0.1:5000`, recebe o texto do usuario e usa automacao de teclado para digitar o conteudo na janela selecionada.

## Principais recursos

- Digitacao automatizada com suporte a caracteres Unicode.
- Interface local, minimalista e direta ao ponto.
- Controle de velocidade para diferentes tipos de campo.
- Atraso inicial de 5 segundos para focar a janela de destino.
- Interrupcao de emergencia ao mover o mouse para o canto superior esquerdo.
- Execucao em `localhost`, sem envio do texto para servicos externos.

## Requisitos

- Python 3.10 ou superior.
- Windows recomendado.
- Permissao do sistema para automacao de teclado e mouse.

## Download

Baixe a versao mais recente em:

https://github.com/Doquinha771/TypeForge/releases/latest

Instale o arquivo `.whl` baixado:

```powershell
python -m pip install typeforge-1.0.0-py3-none-any.whl
```

## Uso

Execute:

```powershell
typeforge
```

Ou rode o arquivo principal diretamente:

```powershell
python TypeForge.py
```

Depois:

1. Abra `http://127.0.0.1:5000`.
2. Cole ou digite o texto.
3. Escolha a velocidade.
4. Clique em `Iniciar`.
5. Foque a janela de destino antes do fim da contagem.

## Observacoes

Durante a digitacao, mover o mouse para o canto superior esquerdo interrompe o processo. Esse recurso funciona como uma parada manual rapida caso a janela errada esteja selecionada ou o texto precise ser cancelado.

## Licenca

MIT.
