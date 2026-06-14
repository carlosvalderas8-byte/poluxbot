#!/usr/bin/env python3
"""PoluxSoberanoBot - Webhook + Polling mode for Telegram"""
import json, os, sys, logging, time
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = "8276739293:AAG75xn881qL6XqLeaSYzoFGC1Ro-ow1jws"
API = f"https://api.telegram.org/bot{TOKEN}"

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

import urllib.request, urllib.parse

def api_call(method, data=None):
    url = f"{API}/{method}"
    if data: data = urllib.parse.urlencode(data).encode()
    try:
        res = urllib.request.urlopen(url, data=data, timeout=30)
        return json.loads(res.read())
    except: return None

def send_message(chat_id, text):
    api_call("sendMessage", {"chat_id": chat_id, "text": text, "parse_mode": "Markdown", "disable_web_page_preview": False})

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"PoluxSoberanoBot running")
    
    def do_POST(self):
        try:
            content_len = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_len)
            update = json.loads(body)
            msg = update.get('message', {})
            chat_id = msg.get('chat', {}).get('id')
            text = msg.get('text', '').strip()
            if chat_id and text:
                process_command(chat_id, text)
        except: pass
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')

def process_command(chat_id, text):
    cmd = text.split()[0].lower() if text.startswith('/') else ''
    if cmd == '/start':
        send_message(chat_id, "🔥 *Bienvenido!*\n\n🎮 VicioPack (3€)\n📄 InvoicePro (1€)\n🚀 RankUp Pro (1-15€)\n🏢 RankUp Business (250€)\n🤖 ViralAgents (5-49€)\n🎬 ViralTik (5€)\n\n💳 PayPal: carlos.valderas8@gmail.com")
    elif cmd == '/menu':
        send_message(chat_id, "📌 /invoicepro /rankuppro /rankupbusiness /viciopack /viralagents /viraltik /contacto")

port = int(os.environ.get('PORT', 8080))
server = HTTPServer(('0.0.0.0', port), Handler)
logging.info(f"Bot server starting on port {port}")
server.serve_forever()
