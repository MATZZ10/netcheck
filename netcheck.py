import argparse
import http.client
import socket
import subprocess
import sys
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser(description='Diagnostik jaringan satu target')
    cmds = parser.add_subparsers(dest='cmd', required=True)
    cmds.add_parser('ping').add_argument('host')
    port = cmds.add_parser('port')
    port.add_argument('host')
    port.add_argument('port', type=int)
    cmds.add_parser('http').add_argument('url')
    a = parser.parse_args()
    try:
        if a.cmd == 'http':
            u = urlsplit(a.url)
            if u.scheme not in ('http', 'https') or not u.hostname or u.username is not None:
                parser.error('Gunakan URL HTTP(S) tanpa kredensial')
            cls = http.client.HTTPSConnection if u.scheme == 'https' else http.client.HTTPConnection
            conn = cls(u.hostname, u.port, timeout=5)
            try:
                conn.request('HEAD', (u.path or '/') + ('?' + u.query if u.query else ''))
                status = conn.getresponse().status
                print(f'HTTP {status}')
                return int(status >= 400)
            finally:
                conn.close()
        if not a.host or a.host.startswith('-') or any(c.isspace() or c in '/\x00' for c in a.host):
            parser.error('Host tidak valid')
        if a.cmd == 'ping':
            return int(subprocess.run(['ping', '-c', '1', a.host], timeout=5).returncode != 0)
        if not 1 <= a.port <= 65535:
            parser.error('Port harus antara 1 dan 65535')
        with socket.create_connection((a.host, a.port), timeout=5):
            print('TCP terhubung')
    except (OSError, ValueError, subprocess.TimeoutExpired, http.client.HTTPException) as e:
        print(f'Gagal: {e}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
