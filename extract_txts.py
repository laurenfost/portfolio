"""
extract_txts.py
uses API key to extract transcripts then load them into txt files
"""


import requests

def load_txt_from_api(ticker, year, quarter, api_key):
    api_url = f'https://api.api-ninjas.com/v1/earningstranscript?ticker={ticker}&year={year}&quarter={quarter}'
    response = requests.get(api_url, headers={'X-Api-Key': api_key})

    if response.status_code == requests.codes.ok:
        # save response text to a .txt file
        with open(f"{ticker}_transcript.txt", "w", encoding="utf-8") as file:
            file.write(response.text)

    else:
        print(f"Error for {ticker}: {response.status_code}, {response.text}")


def main():

    # get txt files of the earnings call transcripts from these finance companies using their ticker name
    tickers = ['GS', 'WFC', 'AXP', 'JPM', 'C', 'MS', 'COF', 'SCHW', 'V', 'MA']
    for ticker in tickers:
        load_txt_from_api(ticker, 2024, 2, "BefpZumLjT4Zf5vpT6Getg==Ixl9p6JorOaDQ6dd")

if __name__ == '__main__':
    main()
