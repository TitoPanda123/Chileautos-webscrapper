from curl_cffi import requests
from concurrent.futures import ThreadPoolExecutor
import time
from bs4 import BeautifulSoup
import random
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import re
import unicodedata
import os
import pandas as pd
import time
import json

from colorama import init, Fore, Style

init(autoreset=True)


max_workers = min(32, (os.cpu_count() or 1) + 4)

proxies = [
        {'http': 'http://5.189.158.162:3128'},
        {'http': 'http://80.251.250.46:60606'},
        {'http': 'http://213.197.136.218:5678'},
        {'http': 'http://142.54.235.9:4145'},
        {'http': 'http://47.74.46.81:3128'},
        {'http': 'http://212.108.135.215:9090'},
        {'http': 'http://107.181.168.145:4145'},
        {'http': 'http://45.172.176.1:59341'},
        {'http': 'http://163.172.170.146:16379'},
        {'http': 'http://13.126.184.76:3128'},
        {'http': 'http://95.66.138.21:8880'},
        {'http': 'http://212.115.232.79:10800'},
        {'http': 'http://203.173.94.2:60606'},
        {'http': 'http://47.122.57.58:8443'},
        {'http': 'http://54.38.44.6:42642'},
        {'http': 'http://8.220.204.92:9098'},
        {'http': 'http://39.101.65.228:80'},
        {'http': 'http://92.204.135.37:4188'},
        {'http': 'http://5.39.69.35:47820'},
        {'http': 'http://4.157.219.21:80'},
        {'http': 'http://67.213.212.53:21576'},
        {'http': 'http://5.39.69.35:51285'},
        {'http': 'http://46.105.105.223:29267'},
        {'http': 'http://45.65.65.18:4145'},
        {'http': 'http://116.169.61.74:8880'},
        {'http': 'http://39.102.208.189:1081'},
        {'http': 'http://8.213.151.128:3128'},
        {'http': 'http://8.211.194.85:808'},
        {'http': 'http://3.126.147.182:3128'},
        {'http': 'http://68.71.241.33:4145'},
        {'http': 'http://43.251.135.85:8080'},
        {'http': 'http://8.211.194.85:8443'},
        {'http': 'http://97.74.229.3:45644'},
        {'http': 'http://38.54.38.116:80'},
        {'http': 'http://67.201.35.145:4145'},
        {'http': 'http://8.220.204.215:3128'},
        {'http': 'http://192.111.130.5:17002'},
        {'http': 'http://8.211.200.183:80'},
        {'http': 'http://38.45.242.117:999'},
        {'http': 'http://91.241.217.58:9090'},
        {'http': 'http://8.39.228.133:39593'},
        {'http': 'http://80.249.112.162:80'},
        {'http': 'http://207.180.253.143:48757'},
        {'http': 'http://54.39.50.68:46351'},
        {'http': 'http://82.223.165.28:62284'},
        {'http': 'http://74.255.219.229:3129'},
        {'http': 'http://51.255.80.151:17363'},
        {'http': 'http://202.40.188.2:1088'},
        {'http': 'http://27.65.242.255:1080'},
        {'http': 'http://188.112.179.204:80'},
        {'http': 'http://177.44.223.109:8080'},
        {'http': 'http://77.225.198.220:4673'},
        {'http': 'http://8.211.51.115:4000'},
        {'http': 'http://199.116.112.6:4145'},
        {'http': 'http://31.41.216.122:3128'},
        {'http': 'http://82.223.165.28:8352'},
        {'http': 'http://180.250.91.50:5678'},
        {'http': 'http://27.109.215.216:80'},
        {'http': 'http://35.176.148.8:1080'},
        {'http': 'http://34.215.74.117:3128'},
        {'http': 'http://37.186.66.36:3629'},
        {'http': 'http://3.90.100.12:80'},
        {'http': 'http://47.74.152.29:8888'},
        {'http': 'http://158.255.77.166:80'},
        {'http': 'http://192.252.215.2:4145'},
        {'http': 'http://188.165.192.99:8962'},
        {'http': 'http://202.51.103.154:5678'},
        {'http': 'http://8.213.195.191:80'},
        {'http': 'http://183.88.244.14:4153'},
        {'http': 'http://201.46.29.115:5678'},
        {'http': 'http://95.46.140.214:1081'},
        {'http': 'http://212.47.244.254:16379'},
        {'http': 'http://3.108.115.48:3128'},
        {'http': 'http://192.252.216.81:4145'},
        {'http': 'http://175.208.59.76:8080'},
        {'http': 'http://35.76.62.196:80'},
        {'http': 'http://217.72.4.39:60606'},
        {'http': 'http://192.252.208.70:14282'},
        {'http': 'http://181.143.64.100:60606'},
        {'http': 'http://200.111.158.234:5678'},
        {'http': 'http://187.44.211.118:4153'},
        {'http': 'http://132.148.167.243:43566'},
        {'http': 'http://170.81.140.79:61437'},
        {'http': 'http://182.52.70.117:4145'},
        {'http': 'http://163.172.177.178:16379'},
        {'http': 'http://176.56.139.90:1080'},
        {'http': 'http://132.148.167.243:62636'},
        {'http': 'http://119.188.93.251:81'},
        {'http': 'http://35.215.216.90:80'},
        {'http': 'http://178.255.44.62:63422'},
        {'http': 'http://202.154.36.103:1080'},
        {'http': 'http://196.11.183.160:8080'},
        {'http': 'http://177.85.157.25:4153'},
        {'http': 'http://176.236.163.37:59311'},
        {'http': 'http://147.135.128.218:80'},
        {'http': 'http://192.111.135.17:18302'},
        {'http': 'http://47.108.159.113:80'},
        {'http': 'http://176.236.37.132:1080'},
        {'http': 'http://47.104.198.111:8081'},
        {'http': 'http://47.238.130.212:8008'},
        {'http': 'http://188.165.192.99:57905'},
        {'http': 'http://60.242.169.0:80'},
        {'http': 'http://51.158.70.223:16379'},
        {'http': 'http://119.95.169.190:8080'},
        {'http': 'http://46.35.9.110:80'},
        {'http': 'http://39.108.162.49:8080'},
        {'http': 'http://84.2.239.42:4153'},
        {'http': 'http://212.47.254.121:16379'},
        {'http': 'http://43.153.207.93:3128'},
        {'http': 'http://91.150.189.122:60647'},
        {'http': 'http://212.47.232.249:16379'},
        {'http': 'http://98.191.0.37:4145'},
        {'http': 'http://42.119.58.14:10003'},
        {'http': 'http://46.209.115.130:2022'},
        {'http': 'http://85.114.53.166:60606'},
        {'http': 'http://8.130.90.177:3128'},
        {'http': 'http://177.93.33.122:999'},
        {'http': 'http://168.234.75.168:80'},
        {'http': 'http://178.255.44.60:22740'},
        {'http': 'http://132.148.128.8:30947'},
        {'http': 'http://172.233.155.25:1080'},
        {'http': 'http://203.95.196.51:8080'},
        {'http': 'http://188.124.15.13:3629'},
        {'http': 'http://8.213.129.15:6666'},
        {'http': 'http://178.79.165.164:7207'},
        {'http': 'http://20.205.61.143:8123'},
        {'http': 'http://138.197.73.198:17574'},
        {'http': 'http://194.147.33.5:8080'},
        {'http': 'http://185.49.31.205:8080'},
        {'http': 'http://8.130.34.44:80'},
        {'http': 'http://105.214.79.197:5678'},
        {'http': 'http://77.87.100.22:60606'},
        {'http': 'http://170.81.141.49:61437'},
        {'http': 'http://156.38.210.140:43496'},
        {'http': 'http://192.111.137.34:18765'},
        {'http': 'http://192.162.232.15:1080'},
        {'http': 'http://177.184.67.109:4145'},
        {'http': 'http://113.160.247.189:4145'},
        {'http': 'http://47.91.110.148:9098'},
        {'http': 'http://115.127.188.78:18'},
        {'http': 'http://171.248.221.99:1080'},
        {'http': 'http://190.92.178.85:36525'},
        {'http': 'http://47.109.83.196:8080'},
        {'http': 'http://187.111.144.102:8080'},
        {'http': 'http://176.88.166.190:5678'},
        {'http': 'http://154.205.152.96:8081'},
        {'http': 'http://47.109.110.100:9080'},
        {'http': 'http://41.21.182.179:5678'},
        {'http': 'http://118.91.175.146:5678'},
        {'http': 'http://116.104.7.88:1080'},
        {'http': 'http://176.119.158.98:1080'},
        {'http': 'http://134.35.23.46:1080'},
        {'http': 'http://185.159.153.234:80'},
        {'http': 'http://184.181.217.201:4145'},
        {'http': 'http://41.204.53.24:80'},
        {'http': 'http://41.204.53.21:80'},
        {'http': 'http://163.172.163.128:16379'},
        {'http': 'http://45.128.133.205:1080'},
        {'http': 'http://149.154.157.17:11222'},
        {'http': 'http://103.216.50.223:8080'},
        {'http': 'http://180.180.216.90:5678'},
        {'http': 'http://178.255.44.60:62193'},
        {'http': 'http://39.102.214.152:3128'},
        {'http': 'http://39.102.210.222:3128'},
        {'http': 'http://149.129.226.9:5441'},
        {'http': 'http://149.129.255.179:8081'},
        {'http': 'http://149.154.157.17:12345'},
        {'http': 'http://38.57.232.46:999'},
        {'http': 'http://103.147.134.234:1080'},
        {'http': 'http://149.129.226.9:8080'},
        {'http': 'http://103.118.47.243:8080'},
        {'http': 'http://142.54.237.38:4145'},
        {'http': 'http://154.0.12.163:80'},
        {'http': 'http://149.154.157.17:10040'},
        {'http': 'http://51.75.126.150:60821'},
        {'http': 'http://5.9.43.85:54829'},
        {'http': 'http://31.148.207.153:80'},
        {'http': 'http://174.77.111.198:49547'},
        {'http': 'http://162.245.185.38:49419'},
        {'http': 'http://176.88.166.215:1080'},
        {'http': 'http://162.241.73.195:54235'},
        {'http': 'http://170.81.108.153:4153'},
        {'http': 'http://169.255.189.105:4145'},
        {'http': 'http://144.76.167.25:43655'},
        {'http': 'http://167.71.39.152:36582'},
        {'http': 'http://92.204.135.37:36069'},
        {'http': 'http://132.148.167.243:40911'},
        {'http': 'http://46.105.105.223:32706'},
        {'http': 'http://200.105.192.6:5678'},
        {'http': 'http://39.104.69.76:3128'},
        {'http': 'http://51.255.80.151:28058'},
        {'http': 'http://149.129.226.9:8081'},
        {'http': 'http://159.65.245.255:80'},
        {'http': 'http://8.209.96.245:45'},
        {'http': 'http://8.219.229.53:8443'},
        {'http': 'http://143.255.140.28:5678'},
        {'http': 'http://103.200.20.56:3128'},
        {'http': 'http://132.148.128.8:51337'},
        {'http': 'http://112.221.46.117:4153'},
        {'http': 'http://132.148.167.243:45518'},
        {'http': 'http://5.42.87.139:8080'},
        {'http': 'http://47.238.134.126:8181'},
        {'http': 'http://130.245.32.202:80'},
        {'http': 'http://44.226.29.99:1080'},
        {'http': 'http://182.252.70.220:8082'},
        {'http': 'http://62.210.15.199:80'},
        {'http': 'http://185.123.101.160:80'},
        {'http': 'http://13.234.24.116:3128'},
        {'http': 'http://91.148.134.48:80'},
        {'http': 'http://137.184.133.124:29521'},
        {'http': 'http://8.219.97.248:80'},
        {'http': 'http://132.148.167.243:20430'},
        {'http': 'http://130.193.126.244:5678'},
        {'http': 'http://192.111.130.2:4145'},
        {'http': 'http://103.111.185.155:1080'},
        {'http': 'http://121.66.105.19:51080'},
        {'http': 'http://122.248.46.26:4145'},
        {'http': 'http://79.134.4.156:8080'},
        {'http': 'http://117.54.114.99:80'},
        {'http': 'http://1.179.151.165:31948'},
        {'http': 'http://46.105.105.223:15640'},
        {'http': 'http://100.1.53.24:5678'},
        {'http': 'http://105.214.25.196:5678'},
        {'http': 'http://115.127.83.142:1234'},
        {'http': 'http://185.191.236.162:3128'},
        {'http': 'http://138.117.116.30:44009'},
        {'http': 'http://60.242.169.2:80'},
        {'http': 'http://47.92.194.235:8118'},
        {'http': 'http://61.129.2.212:8080'},
        {'http': 'http://115.133.237.17:4153'},
        {'http': 'http://122.152.4.133:6000'},
        {'http': 'http://194.247.173.17:8080'},
        {'http': 'http://72.195.114.184:4145'},
        {'http': 'http://181.114.224.37:8080'},
        {'http': 'http://181.114.224.169:8080'},
        {'http': 'http://46.161.194.242:8080'},
        {'http': 'http://188.132.150.86:8080'},
        {'http': 'http://154.85.58.149:80'},
        {'http': 'http://47.91.89.3:80'},
        {'http': 'http://77.232.128.191:80'},
        {'http': 'http://8.213.129.20:3128'},
        {'http': 'http://68.71.251.134:4145'},
        {'http': 'http://8.215.3.250:8081'},
        {'http': 'http://35.176.148.8:3128'},
        {'http': 'http://185.101.16.52:80'},
        {'http': 'http://20.205.61.143:80'},
        {'http': 'http://47.237.107.41:3128'},
        {'http': 'http://79.96.240.105:59246'},
        {'http': 'http://104.200.135.46:4145'},
        {'http': 'http://8.213.215.187:3128'},
        {'http': 'http://190.12.95.170:37209'},
        {'http': 'http://188.166.197.129:3128'},
        {'http': 'http://190.14.5.163:5678'},
        {'http': 'http://101.36.102.78:8168'},
        {'http': 'http://109.238.222.1:4153'},
        {'http': 'http://104.37.135.145:4145'},
        {'http': 'http://105.214.106.146:5678'},
        {'http': 'http://103.248.120.5:8080'},
        {'http': 'http://41.209.10.214:8080'},
        {'http': 'http://129.213.89.36:80'},
        {'http': 'http://8.130.54.67:7890'},
        {'http': 'http://103.224.48.38:31433'},
        {'http': 'http://186.248.87.172:5678'},
        {'http': 'http://80.67.8.6:80'},
        {'http': 'http://221.6.139.190:9002'},
        {'http': 'http://47.119.22.156:9080'},
        {'http': 'http://139.159.186.139:18080'},
        {'http': 'http://47.104.27.249:3128'},
        {'http': 'http://103.140.74.200:5678'},
        {'http': 'http://47.89.159.212:31281'},
        {'http': 'http://47.91.29.151:8081'},
        {'http': 'http://200.29.109.112:14888'},
        {'http': 'http://39.104.57.33:9080'},
        {'http': 'http://213.233.177.134:80'},
        {'http': 'http://122.116.125.115:8888'},
        {'http': 'http://103.130.219.1:45315'},
        {'http': 'http://18.138.51.48:55293'},
        {'http': 'http://103.144.18.34:1080'},
        {'http': 'http://192.111.129.145:16894'},
        {'http': 'http://181.143.181.34:8080'},
        {'http': 'http://160.86.242.23:8080'},
        {'http': 'http://202.189.11.149:8123'},
        ]


# Headers generales
headers_base = {
    "accept": "application/json",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "es,es-ES;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "cache-control": "no-cache",
    "content-type": "application/json",
    "cookie": "csnclientid=7C71FBBC-EEDB-4946-A51F-B7AD6785DE0C; ...",  
    "user-agent": "Mozilla/5.0 (Linux; Android 13; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36 Edg/132.0.0.0",  
    "referer": "https://www.chileautos.cl/vehiculos/autos-veh%C3%ADculo/",
    "sec-ch-ua": "\"Not A(Brand\";v=\"8\", \"Chromium\";v=\"132\", \"Microsoft Edge\";v=\"132\"",
    "sec-ch-ua-mobile": "?1",
    "sec-ch-ua-platform": "\"Android\"",
}

cookies_manual = {
    'csnSessionId': 'Lv3Rfp1M4U2lP8Q4CpU1XAAAFfIMW1n%2F2XxwFniAsnoTnp8KVz1XYaEUT818QYnAQdn46g%3D%3D',
    'csncidcf': 'E446C862-E07E-497A-A8E8-6877472F70A5'
}
headers_base["cookie"] = "; ".join([f"{k}={v}" for k, v in cookies_manual.items()])

# Configuración de logging
logging.basicConfig(level=logging.INFO)

# Función para realizar solicitudes con sesión
def realizar_solicitud_con_sesion(url, session, cookies=None, max_reintentos=5):
    intentos = 0
    while intentos < max_reintentos:
        try:
            # Copia de los headers base
            headers = headers_base.copy()
            # Formatear las cookies si existen
            if cookies:
                headers["cookie"] = "; ".join([f"{k}={v}" for k, v in cookies.items()])
            
            # Realizar la solicitud
            response = session.get(url, headers=headers, impersonate="chrome99_android", proxies=random.choice(proxies))
            
            
            if response.status_code == 200:
                #print(f"Acceso exitoso a {url}")
                
                return response
            else:
                logging.warning(f"Error {response.status_code} al acceder a {url}. Reintentando...")
        except Exception as e:
            logging.error(f"Error en la solicitud a {url}: {e}")
        time.sleep(random.uniform(300,301))
        intentos += 1
    
    logging.error(f"No se pudo acceder a {url} después de {max_reintentos} intentos.")
    return None

def limpiar_texto(texto):
    # Normalizar el texto a Unicode NFKD para eliminar caracteres especiales
    texto = unicodedata.normalize('NFKD', texto)
    texto = texto.encode('ascii', 'ignore').decode('utf-8')  # Eliminar caracteres no ASCII

    # Eliminar caracteres no deseados excepto letras, números y espacios
    texto = re.sub(r'[^\w\sáéíóúñÁÉÍÓÚÑ]', '', texto)
    
    # Reemplazar espacios no visibles (incluyendo \u00A0, \t, etc.) por un espacio normal
    texto = re.sub(r'\s+', ' ', texto)
    
    # Eliminar comillas especiales o caracteres invisibles
    texto = re.sub(r'[\u201C\u201D\u2018\u2019]', '', texto)
    
    texto.replace('"', '')
    texto = texto.strip()
    
    return texto




def obtener_cookies_iniciales(session):
    # Realiza una solicitud inicial para obtener las cookies necesarias
    url = "https://www.chileautos.cl/mobiapi/chileautos/v1/stock/listing?p=TipoVeh%C3%ADculo.Autos.&pg=1&ni=18"
    headers = headers_base.copy()
    response = session.get(url, headers=headers, impersonate="chrome99_android")
    if response.status_code == 200:
        logging.info("Cookies iniciales obtenidas con éxito.")
        
        return response.cookies.get_dict()
    else:
        logging.error(f"Error al obtener cookies iniciales: {response.status_code}")
        return None

def extraer_vehiculos(html):
    soup = html.json()
    
    # Encontrar todos los contenedores de vehículos
    vehiculos = soup.get("result")
    
    # Lista para almacenar la información de los vehículos
    lista_vehiculos = []
    
    for vehiculo in vehiculos:
        try:
            año = int(vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("year"))
            moneda = vehiculo.get("displayPrice").get("preInfo")
            auto = vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("make") 
            precio = int(limpiar_texto(vehiculo.get("displayPrice").get("price")))
            condicion = vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("condition_of_vehicle")
            data = vehiculo.get("keyDetails")
            combustible = vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("fuel_type")
            id = vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("content_ids")
            transmision = ""
            kilometraje = 0
            modelo = vehiculo.get("saveItemAction").get("tracking").get("fb").get("attributes").get("model")
            variantes = vehiculo.get("displayTitle").split(" ")
            variante = ""
            traccion = "4x2"
            
            for a in range(3, len(variantes)):
                if a != len(variantes):
                      variante += variantes[a]
                      variante += " "
                else:
                    variante += variantes[a]
            variante = variante[:-1]
                
            for x in data:
                try:
                
                    if x.split(" ")[1] == 'km':
                        kilometraje =  int(limpiar_texto(x.split(" ")[0]))
                        
                        
                
                except:
                    None
                    
                try:
                    if x == 'Automática':
                      transmision = "automatica"
                    elif x == 'Manual':
                      transmision = "manual"
                    else:
                        transmision = ""
                except:
                    transmision = ""
            for palabra in variantes:
                if "4x4" == palabra.lower():
                    traccion = "4x4"  
                if "4wd" == palabra.lower():        
                    traccion = "4x4"
                    
                else:
                    None
            
            
            
            detalles_url = f"https://www.chileautos.cl{vehiculo.get("webDetailsUrl")}"
            print(
                f"{Fore.CYAN}MARCA:{Style.RESET_ALL} {auto}   "
                f"{Fore.CYAN}MODELO:{Style.RESET_ALL} {modelo}   "
                f"{Fore.CYAN}VERSIÓN:{Style.RESET_ALL} {variante}   "
                f"{Fore.YELLOW}PRECIO:{Style.RESET_ALL} ${precio:,}   "
                f"{Fore.MAGENTA}COMBUSTIBLE:{Style.RESET_ALL} {combustible}   "
                f"{Fore.GREEN}KILOMETRAJE:{Style.RESET_ALL} {kilometraje:,} km"
            )
            
            lista_vehiculos.append({
                "fecha_scrapeo": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "año": año,
                "modelo": modelo,
                "version": variante.lower(),
                "condicion": condicion,
                "traccion": traccion,
                'marca': auto,
                'precio': precio,
                'kilometraje': kilometraje,
                'transmision': transmision,
                'combustible': combustible,
                'moneda': moneda,
                'id':id,
                'url_detalles': detalles_url
            })
            
        except AttributeError as e:
            
            continue
    
    return lista_vehiculos


def obtener_productos_con_sesion():
    paginas = [
        ['https://www.chileautos.cl/mobiapi/chileautos/v1/stock/listing?p=TipoVeh%C3%ADculo.Autos.&pg=', 6000],
    ]
    productos_totales = []
    
    
    session = requests.Session()
    try:
        
        cookies = obtener_cookies_iniciales(session)
        if cookies:
            headers_base["cookie"] = "; ".join([f"{k}={v}" for k, v in cookies.items()])
        else:
            logging.error("No se pudieron obtener cookies iniciales.")
        
        print(f"Trabajando con {max_workers} hilos")
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = []
            for base_url, total_paginas in paginas:
                for pagina in range(total_paginas):
                    url = f"{base_url}{pagina}&ni=18"
                    futures.append(executor.submit(realizar_solicitud_con_sesion, url, session, cookies))
                    


            for future in futures:
                response = future.result()
                if response:
                    cookies = response.cookies.get_dict()  
                    productos_totales.extend(extraer_vehiculos(response))
    
    finally:
        
        session.close()
    
    print(f"{len(productos_totales)} autos tomados")
    return productos_totales

def crear_base_datos(nombre_archivo, tienda):
    productos = tienda()
    with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
        json.dump(productos, archivo, ensure_ascii=False, indent=4)

def formato_excel(json):
    fecha = []
    marca = []
    año = []
    modelo = []
    version = []
    condicion = []
    precio = []
    kilometraje = []
    transmision = []
    combustible = []
    moneda = []
    url_detalles = []
    traccion =[]
    id = []

    for datos in json:
        fecha.append(datos["fecha_scrapeo"])
        marca.append(datos["marca"])
        año.append(datos["año"])
        modelo.append(datos["modelo"])
        version.append(datos["version"])
        traccion.append(datos["traccion"])
        condicion.append(datos["condicion"])
        precio.append(datos["precio"])
        kilometraje.append(datos["kilometraje"])
        transmision.append(datos["transmision"])
        combustible.append(datos["combustible"])
        moneda.append(datos["moneda"])
        url_detalles.append(datos["url_detalles"])
        id.append(datos["id"])
    
    vehiculos_dict = {
    "fecha": fecha,
    "marca": marca,
    "modelo": modelo,
    "version": version,
    "año": año,
    "traccion": traccion,
    "condicion": condicion,
    "precio": precio,
    "kilometraje": kilometraje,
    "transmision": transmision,
    "combustible": combustible,
    "id": id,
    "moneda": moneda,
    "url_detalles": url_detalles
    }
    
    return pd.DataFrame(vehiculos_dict)


import pandas as pd
from tkinter import Tk
from tkinter.filedialog import asksaveasfilename
from openpyxl import load_workbook

def guardar_excel_con_autoajuste(dataframe):
    try:
        root = Tk()
        root.withdraw()

        ruta_archivo = asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Archivos Excel", "*.xlsx")],
            initialfile="chileautos.xlsx",
            title="Guardar archivo Excel como..."
        )

        if ruta_archivo:
            # Primero guarda el archivo
            dataframe.to_excel(ruta_archivo, index=False)

            # Luego abre el archivo con openpyxl para ajustar columnas
            wb = load_workbook(ruta_archivo)
            ws = wb.active

            for col in ws.columns:
                max_length = 0
                column = col[0].column_letter  # Letra de la columna
                for cell in col:
                    try:
                        if cell.value:
                            max_length = max(max_length, len(str(cell.value)))
                    except:
                        pass
                # Ajuste con margen
                adjusted_width = max_length + 2
                ws.column_dimensions[column].width = adjusted_width

            wb.save(ruta_archivo)
            print(f"✅ Archivo guardado y columnas ajustadas: {ruta_archivo}")
        else:
            print("❌ Operación cancelada por el usuario.")
    except Exception as e:
        print(f"⚠️ Error al guardar con autoajuste: {e}")



def mostrar_banner():
    banner = Fore.MAGENTA + Style.BRIGHT + r"""
                    ,--,                                
            ,--. ,---.'|                                
        ,--/  /| |   | :                     ,----..    
        ,---,': / ' :   : |             ,--,   /   /   \   
        :   : '/ /  |   ' :           ,'_ /|  |   :     :  
        |   '   ,   ;   ; '      .--. |  | :  .   |  ;. /  
        '   |  /    '   | |__  ,'_ /| :  . |  .   ; /--`   
        |   ;  ;    |   | :.'| |  ' | |  . .  ;   | ;  __  
        :   '   \   '   :    ; |  | ' |  | |  |   : |.' .' 
        |   |    '  |   |  ./  :  | | :  ' ;  .   | '_.' : 
        '   : |.  \ ;   : ;    |  ; ' |  | '  '   ; : \  | 
        |   | '_\.' |   ,/     :  | : ;  ; |  '   | '/  .' 
        '   : |     '---'      '  :  `--'   \ |   :    /   
        ;   |,'                :  ,      .-./  \   \ .'    
        '---'                   `--`----'       `---`      
    """ + Fore.YELLOW + "              CHILEAUTOS SCRAPER by Nicolás Stade\n"
    print(banner)

if __name__ == "__main__":
    
    mostrar_banner()
    time.sleep(2)
    print(Fore.YELLOW + Style.BRIGHT + "\n⚠️  Atención:" + Style.RESET_ALL)
    print("Es normal que el script se detenga momentáneamente si la API se satura.")
    print("Por favor, espera. El sistema reintentará automáticamente y continuará el proceso.")
    print(Fore.CYAN + "Al finalizar, se abrirá una ventana para guardar el archivo Excel." + Style.RESET_ALL)

    time.sleep(7)
    productos = obtener_productos_con_sesion()
    
    
    df = formato_excel(productos)
    
    print("Datos obtenidos y formateados correctamente.")
    guardar_excel_con_autoajuste(df)


