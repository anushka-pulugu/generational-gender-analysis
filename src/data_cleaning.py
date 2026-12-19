import pandas as pd

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    df = df.dropna(subset=['age3']).copy()
    
    age_order = ['18 - 34', '35 - 64', '65 and up']
    df['age3'] = pd.Categorical(df['age3'], categories=age_order, ordered=True)
    
    questions = ['q0001', 'q0005', 'q0015', 'q0017', 'q0018', 'q0022']
    for col in questions:
        df[col] = df[col].replace('No answer', pd.NA)
        
    df['asks_verbal_consent'] = (
        df['q0020_0002']
        .where(df['q0020_0002'].notna())
        .map(lambda x: 'Yes' if x != 'Not selected' else 'No')
    )
    
    return df
