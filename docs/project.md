# Morph

## Objetivos

- O sistema tem como objetivo ser um gestor empresarial voltado para a modularização e personalização. Sua característica
  principal gira em torno de não ser um sistema destinado para um único nicho, mas sim, de ser um sistema que evolui e se adapta
  conforme o negócio.

## Requisitos funcionais

- O sistema deve ser um ERP
- O sistema deve ser personalizavel e modular
- A cobrança deve ser por módulos contratados
- O sistema deve possuir free trial

## Requisitos não funcionais

- O sistema deve funcionar com APIs
- O sistema deve ser multi-tenant
- O sistema funciona como um Saas

## Funcionamento

- Cliente se registra com free trial na aplicação
- Modulariza seu sistema, rotula seus campos e define o brand kit
- Após o free trial, ou exceder o uso gratuito, o cliente contrata ou não o software

## Arquitetura

- O sistema será desenvolvido de forma genérica, ou seja, tratamento de campos de cadastro, por exemplo, será com People, independentemente
  se será paciente ou cliente, será uma pessoa.
- A forma como o sistema modularizará a aplicação será utilizando o algoritmo de tradução, por exemplo, terá Cadastro de person (esse person poderá ser traduzido como paciente, cliente, pet, etc.) esse "dicionário" será um JSON armazenado no banco de dados do cliente.
- No MVP, trabalharemos com presets de tradução. Após o primeiro deploy, trabalharemos utilizando IA com base na documentação do projeto para
  gerar a "tradução".
