import pandas as pd, sys
short={'climate change':'GWP','ozone depletion':'OD','energy resources: non-renewable':'FRS','photochemical oxidant formation: human health':'POF','eutrophication: marine':'MEu','acidification: terrestrial':'TA','ecotoxicity: freshwater':'FEco','ecotoxicity: marine':'MEco','ecotoxicity: terrestrial':'TEco','eutrophication: freshwater':'FEu','human toxicity: carcinogenic':'HTc','human toxicity: non-carcinogenic':'HTnc','ionising radiation':'IR','land use':'LU','material resources: metals/minerals':'MRS','particulate matter formation':'PM','water use':'WU'}
f=sys.argv[1]
S=pd.read_excel(f,sheet_name='S_share_% (Eq4)',index_col=0).loc[list(short)].rename(index=short)
sysd=pd.read_excel(f,sheet_name='system (Eq3)',index_col=0).loc[list(short)].rename(index=short)
pd.set_option('display.width',250)
print(sysd[['direction','closure']].T.to_string())
print('Cu upper %', (sysd.iloc[:,-1]*100).round(1).to_dict())
print(S.T.round(1).to_string())
mats=['Steel','Aluminium','Copper','Plastics','Rubber','Glass','Magnesium','GFRP','Lithium','Nickel','Cobalt','Manganese','Graphite']
print('principal material carrier:', {c:(S.loc[c,mats].idxmax(), round(S.loc[c,mats].max(),1)) for c in S.index})
print('all materials total %:', S[mats].sum(axis=1).round(1).to_dict())
