import http.server
import subprocess
import sys
import threading
from pathlib import Path
from unittest.mock import patch

from netcheck import main


def run(*args):
    return subprocess.run([sys.executable, Path(__file__).with_name('netcheck.py'), *args], capture_output=True)


if __name__ == '__main__':
    with http.server.HTTPServer(('127.0.0.1', 0), http.server.SimpleHTTPRequestHandler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        port = str(server.server_port)
        assert run('port', '127.0.0.1', port).returncode == 0
        assert run('http', f'http://127.0.0.1:{port}/').stdout.strip() == b'HTTP 200'
        assert run('http', f'http://127.0.0.1:{port}/nonexistent-file').returncode == 1
        server.shutdown()
    assert run('port', 'localhost', '65536').returncode == 2
    with patch.object(sys, 'argv', ['netcheck', 'ping', 'localhost']), patch('subprocess.run') as ping:
        ping.return_value.returncode = 0
        assert main() == 0
        ping.assert_called_once_with(['ping', '-c', '1', 'localhost'], timeout=5)
    print('OK')
