from utils.data_loader import DataLoader

def main():

    sciezka_pliku = "data/health_fitness_dataset.csv"

    loader = DataLoader(sciezka_pliku)

    df=loader.load_csv()

    if df is not None:
        print(df.head()); print() # pierwsze 5 linii
        # print(df)

if __name__ == '__main__':
    main()
