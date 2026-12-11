# A centralidade do tráfico de drogas nas prisões de mulheres

### Dados dos presídios femininos do interior do Mato Grosso do Sul

O gráfico abaixo acompanha a relação entre o crime anterior e o crime atual entre mulheres privadas de liberdade no interior de Mato Grosso do Sul, onde o tráfico de drogas concentra tanto o primeiro encarceramento quanto o retorno ao sistema. Aqui estão o script em Python que gera a visualização e a base de fluxos agregados usada no relatório.

![Fluxo entre o crime da prisão anterior e o crime da prisão atual](imagens/sankey_crimes_ponderado.png)

## O relatório

O gráfico integra o *Diagnóstico com perspectiva de gênero e atendimento pela Defensoria Pública das mulheres que cumprem pena no regime fechado* (2026), elaborado pela Defensoria Pública de Mato Grosso do Sul em uma atuação conjunta do NUDEM, NUCRIM, NUSPEN, Núcleo Criminal de Segunda Instância e Coordenadoria de Pesquisas e Estudos (CPES).

A pesquisa dá continuidade ao levantamento feito em 2022 em Campo Grande e passa a cobrir todas as seis unidades femininas de regime fechado do interior do estado: Corumbá, Jateí, Ponta Porã, Rio Brilhante, São Gabriel do Oeste e Três Lagoas. Entre novembro de 2025 e julho de 2026, a equipe realizou 488 entrevistas presenciais válidas, o que corresponde a cerca de dois terços da população custodiada nessas unidades. Além da dinâmica criminal, o documento analisa perfil demográfico, escolaridade, trabalho, maternidade, trajetórias de violência e acesso à saúde no cárcere.

O relatório completo está disponível em [relatorio/relatorio_diagnostico_genero_nudem.pdf](relatorio/relatorio_diagnostico_genero_nudem.pdf).

## Como reproduzir o gráfico

A tabela `dados/crimes_sankey_fluxos.csv` reúne os fluxos agregados entre categorias de crime, sem identificação das entrevistadas. Para gerar novamente `imagens/sankey_crimes_ponderado.png`:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python sankey_crimes.py
```

No Linux ou macOS, ative o ambiente virtual com `source .venv/bin/activate`.
