"""
利用規約のHTML全体を出力する
"""
import requests
from bs4 import BeautifulSoup
from exceptions import TermsOfServiceMultipleFoundException, TermsOfServiceNotFoundException


def fetch_terms_of_service_html(url: str):  # pylint: disable=missing-function-docstring
    response = requests.get(url, timeout=10)
    response.encoding = response.apparent_encoding

    parsed_html = BeautifulSoup(response.text, 'html.parser')
    all_terms_of_service_html = parsed_html.find_all(
        'section', class_='wrapHINAGATA')

    number_of_terms_of_service_html = len(all_terms_of_service_html)

    if number_of_terms_of_service_html >= 2:
        raise TermsOfServiceMultipleFoundException()
    if number_of_terms_of_service_html == 0:
        raise TermsOfServiceNotFoundException()

    return str(all_terms_of_service_html[0])


if __name__ == "__main__":
    terms_of_service_html = fetch_terms_of_service_html(
        'https://kiyaku.jp/hinagata/gp.html'
    )
    print(terms_of_service_html)
