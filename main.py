from modules.download_dataset import download_csv



url = "https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz"
file_path = "data/processes_data/brut_data_off.csv.gz"

# Download of the massive openfoodfact csv with this optimized function
download_csv(url, file_path)