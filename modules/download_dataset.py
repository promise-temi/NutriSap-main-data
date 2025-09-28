import requests

def main():
    download_csv()



def download_csv(url:str, file_path:str, binary:bool = True):
    """
    This function is made to download massive or compressed data.
    It takes as parameters the url of the wanted dataset online.
    And takes the path wich it should be saved in.
    """
    response = requests.get(url, stream=True)

    if response.status_code == 200:
        print('Start of the data downloading')
        try:
            if binary:
                mode = 'ab'
            else:
                mode = 'a'
                
            with open(file_path, mode)  as file :
                for chunk in response.iter_content(chunk_size=10_000):
                    file.write(chunk)
        except:
            print('Something went wrong...')

        finally:
            print("Data downloaded successfuly")



if __name__=="__main__":
    main()