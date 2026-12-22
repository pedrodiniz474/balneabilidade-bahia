"""Atualiza os dados incorporados ao HTML após a execução do notebook."""
from pathlib import Path
import json
import pandas as pd

root = Path(__file__).resolve().parents[1]
df = pd.read_csv(root / 'data/balneabilidade_tratada.csv')
html = root / 'docs/index.html'
categorias = ['Imprópria', 'Própria', 'Indisponível']
chaves = ['ano', 'mes', 'costa_ponto', 'id']
if df[['ano','mes','costa_ponto','ponto_codigo']].isna().any().any() or not df.categoria.isin(categorias).all():
    raise ValueError('Verifique os campos de agrupamento e as categorias.')
pontos = sorted(df.ponto_codigo.unique())
df['id'] = df.ponto_codigo.map({nome: i for i, nome in enumerate(pontos)})
tabela = (df.groupby(chaves + ['categoria']).size().unstack(fill_value=0)
          .reindex(columns=categorias, fill_value=0).reset_index())
dados = json.dumps([pontos, tabela.values.tolist()], ensure_ascii=False, separators=(',', ':')).replace('<',r'\u003c')
linhas = html.read_text(encoding='utf-8').splitlines(keepends=True)
prefixo = 'const [points,rows]='
indice, = [i for i,l in enumerate(linhas) if l.startswith(prefixo)]
linhas[indice] = prefixo + dados + ';\n'
html.write_text(''.join(linhas), encoding='utf-8')
print(f'{len(df)} registros distribuídos em {len(pontos)} pontos.')
