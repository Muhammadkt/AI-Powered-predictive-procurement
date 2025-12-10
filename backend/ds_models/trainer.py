"""Simple trainer that fits Prophet per category and saves model artifacts with joblib."""
import os
import argparse
import pandas as pd
import joblib
from prophet import Prophet

parser = argparse.ArgumentParser()
parser.add_argument('--data', default='data/procurement.csv')
parser.add_argument('--out', default='ds_models/models')
args = parser.parse_args()

os.makedirs(args.out, exist_ok=True)

if __name__ == '__main__':
    df = pd.read_csv(args.data, parse_dates=['order_date'])
    for cat, group in df.groupby('category'):
        g = group[['order_date', 'bid_price']].rename(columns={'order_date':'ds','bid_price':'y'})
        if len(g) < 30:
            print(f"Skipping {cat} (not enough rows)")
            continue
        m = Prophet()
        m.fit(g)
        path = os.path.join(args.out, f'prophet_{cat}.pkl')
        joblib.dump(m, path)
        print('Saved', path)
