"""
利用規約のHTML全体を出力する
"""
import requests
from bs4 import BeautifulSoup
from exceptions import TermsOfServiceMultipleFoundException, TermsOfServiceNotFoundException

TERMS_OF_SERVICE_URL = 'https://kiyaku.jp/hinagata/gp.html'

response = requests.get(TERMS_OF_SERVICE_URL, timeout=10)
response.encoding = response.apparent_encoding

parsed_html = BeautifulSoup(response.text, 'html.parser')
all_terms_of_service_html = parsed_html.find_all(
    'section', class_='wrapHINAGATA')

number_of_terms_of_service_html = len(all_terms_of_service_html)

if number_of_terms_of_service_html >= 2:
    raise TermsOfServiceMultipleFoundException()
if number_of_terms_of_service_html == 0:
    raise TermsOfServiceNotFoundException()

terms_of_service_html = all_terms_of_service_html[0]

print(terms_of_service_html)
