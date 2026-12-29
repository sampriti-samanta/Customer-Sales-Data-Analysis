import pandas as pd  # noqa: I001

def load_data():

    df = pd.read_csv(r"E:\Python Project Real\DATA\RAW\messy_customer_sales_data.csv")
    return df


if __name__ == "__main__":

   df = load_data()
   print(df.head())
