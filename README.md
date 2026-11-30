Sistema de Loja em Python

Projeto de loja virtual desenvolvido para praticar **Programação Orientada a Objetos (POO)** e os padrões de projeto **State** e **Strategy**.

## Funcionalidades

- Listar produtos disponíveis.
- Adicionar, remover e editar itens do pedido.
- Calcular subtotais e valor total.
- Finalizar a compra usando pagamento simulado por PIX ou cartão.
- Controlar os estados do pedido: aberto e pago.

## Organização dos arquivos

- `projetoenglish.py`: ponto de entrada do programa.
- `product.py` e `order_item.py`: produtos e itens do pedido.
- `order.py` e `order_states.py`: pedido e seus estados (State).
- `payment.py`: formas de pagamento (Strategy).
- `store.py`: menu e coordenação da loja.

Mantenha todos os arquivos `.py` na mesma pasta.
