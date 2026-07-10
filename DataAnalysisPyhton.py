    
import openpyxl 

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

##-----------------------------------------------------------------------------Importar Datos


#--------------------------------------Desde Archivo Local de Excel
df=pd.read_excel('datos_hsbc',sheet_name='blabla')



#--------------------------------------Desde URL
#Contiene información sobre solicitantes de préstamos, su historial crediticio y si cumplieron con el pago.Desde GitHub:

#"Credit Scoring" (Riesgo de Crédito)":

url = 'https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/credit.csv'
df=pd.read_csv(url)


#-------------------------------------------------------------------------------Exploración Inicial de la base (Data Wrangling)
#Primeros renglones
print(df.head())

#¿Qué columnas tiene?
print(df.columns)

#¿Cuántos renglones y columnas tiene?
print(df.shape)

#Hay valores Nulos? (Valores faltantes por columna)
print(df.isnull().sum())

#Resumen estadístico de los montos de crédito
print(df['amount'].describe())

# Tipos de datos
print(df.info())

#rango de una columna
print(df['amount'].max())
print(df['amount'].min())

#Estadísticas descriptivas de todas las columnas 
print(df.describe())

# ¿Cuántos clientes "buenos" (1) vs "malos" (2) hay en el dataset?
print(df['default'].value_counts())
print(df['default'].values)

# ¿Cuál es la proporción (en porcentaje)?
print(df['default'].value_counts(normalize=True)*100)

#Número de valores únicos
print(df['purpose'].unique())

#¿Cuál es el monto promedio de préstamos?
print(df['amount'].mean())

# Los datos que mas se repiten
print(df['amount'].value_counts().head(5))


# ¿Cuál es la duración (months_loan_duration) más frecuente en los créditos? (Pista: usa .mode())

print(df['months_loan_duration'].mode())

print(df['months_loan_duration'].value_counts().head(5))

#- Crea un filtro: Genera un nuevo DataFrame llamado high_risk que solo contenga a los clientes que 
# tienen savings_balance == '< 100 DM' (ahorros bajos) y que ya hayan tenido un default.

high_risk=df[(df['savings_balance']=='< 100 DM') & (df['default']==2)]

print(f"Total de clientes detectados de alto riesgo detectados: {len(high_risk)}")



#---------------------------------------------------------------------------------DATA CLEANING

#------------------------TRANSFORMACIÓN DE VARIABLES(MAPPING)
print(df.columns)
print(df['savings_balance'].value_counts())
# Definimos el orden lógico de los ahorros

mapa_ahorros={
    '< 100 DM':0,        
'unknown':1,         
'101 - 500 DM':2,     
'501 - 1000 DM':3,     
'> 1000 DM':4         
}
# Creamos la nueva columna numérica
df['savings_score']=df['savings_balance'].map(mapa_ahorros)

print(df['savings_score'].head(5))

# Ahora sí podemos sacar un promedio de "nivel de ahorro" por categoría de riesgo
print(df.groupby('default')['savings_score'].mean())


# Ver el promedio, el ahorro mínimo y el máximo por cada grupo de riesgo
print(df.groupby('default')['savings_score'].agg(['mean', 'min', 'max', 'count']))

#----------------------------El "Binning": Mapping de números a categorías
cortes=[0,25,45,65,100]
etiquetas=['Estudiante_Junior','Adulto_Joven','Senior', 'Retiro']

df['segmento_edad']=pd.cut(df['age'],bins=cortes, labels=etiquetas)

print(df[['age','segmento_edad']].head(5))


#-----------------------------MISSING VALUES 

print(df.isnull().sum())


mediana_amount=df['amount'].median()

df['amount']=df['amount'].fillna(mediana_amount)





#Usa pd.cut() para crear una columna llamada tipo_prestamo que divida la columna amount en 3 categorías:
#  'Pequeño', 'Mediano' y 'Grande'.

#Verifica si después de hacer el mapping de savings_score que hicimos antes, quedaron valores nulos (NaN).


cat=[0,1365,3972,18424]
seg=['pequeño','mediano','grande']

df['tipo_prestamo']=pd.cut(df['amount'], bins= cat, labels=seg)

print(df[['amount','tipo_prestamo']].head(8))

print((df['savings_balance']=='unknown').sum())

df['savings_balance']=df['savings_balance'].replace('unknown', np.nan)


print(df['savings_balance'].isnull().sum())

print(df['savings_balance'].head(10))

valor_comun=df['savings_balance'].mode()[0]
print(valor_comun)

df['saving_balance_limpia']=df['savings_balance'].fillna(valor_comun)
print(df.columns)


print(df['saving_balance_limpia'].head(5))

print(df.isnull().sum())

#------------------------------------ .transform()

def imputar_por_grupo(serie):
    return serie.fillna(serie.mode()[0] if not serie.mode().empty else "desconocido")

df['savings_balance_pro']=df.groupby('job')['savings_balance'].transform(imputar_por_grupo)


#------------------------------------ .dropna()
#Para filas 'any' si por lo menos hay uno NA, 'all' si todo es NA
df.dropna(axis='0', how='any')
df.dropna(axis='0', how='all')

#Para columnas 'any' si por lo menos hay uno NA, 'all' si todo es NA
df.dropna(axis=1, how='any')
df.dropna(axis=1, how='all')

#Borra la fila si el nulo está en esas columnas
df.dropna(axis=0, subset=['amount', 'age'])

#Solo deja las filas que tengan al menos n valores reales. Es ideal para limpiar registros que están casi vacíos.



#--------------------------------------- flgs de nulos .isna()

df['savings_are_inputed']=df['savings_balance'].isna()


#-------------------------------------.any()
print(df.isna().values.any())

print(df.columns[df.isna().any()])

#------------------------------------.drop_duplicates()
#Eliminar duplicados manteniendo solo la primera aparición
df=df.drop_duplicates()

#...................................-.str.strip() .str.lower()}
#Eliminar espacios en blanco y poner todo en minúsculas para estandarizar
df['job']= df['job'].str.strip().str.lower()

#..................................-.rename()
# Renombrar para mayor claridad
df=df.rename(columns={
    'amount':'loan_amount',
    'default':'has_default',
    'age': 'client_age'})



#Guardar el dataframe 'df' en un archivo excel

df.to_excel('analisis_riesgo_credito.xlsx', index=False, sheet_name='datos_limpios')














