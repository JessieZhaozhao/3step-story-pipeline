"""
三步式生文流水线 - Python 本地代理服务器
替代 Node.js 版本，解决浏览器 CORS 限制

使用方式：
  python server.py
  然后访问 http://localhost:8787
"""

import http.server
import json
import urllib.request
import urllib.error
import os
import sys

PORT = 8787
INDEX_HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')


class ProxyHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # 静默日志
        pass

    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            try:
                with open(INDEX_HTML, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.end_headers()
                self.wfile.write(content.encode('utf-8'))
            except Exception as e:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Not found')
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": True, "message": "Invalid JSON"}).encode())
            return

        endpoint = data.get('endpoint', '')
        headers = data.get('headers', {})
        req_body = data.get('body', '')

        if self.path == '/api/proxy':
            self._handle_proxy(endpoint, headers, req_body)
        elif self.path == '/api/test':
            self._handle_test(endpoint, headers, req_body)
        elif self.path == '/api/save':
            self._handle_save(data)
        else:
            self.send_response(404)
            self.end_headers()

    def _handle_proxy(self, endpoint, headers, req_body):
        """流式代理 LLM API 请求"""
        try:
            req = urllib.request.Request(
                endpoint,
                data=req_body.encode('utf-8') if isinstance(req_body, str) else req_body,
                headers=headers,
                method='POST'
            )
            resp = urllib.request.urlopen(req)

            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.send_header('Cache-Control', 'no-cache')
            self.send_header('Connection', 'keep-alive')
            self.end_headers()

            # 流式转发
            while True:
                chunk = resp.read(4096)
                if not chunk:
                    break
                self.wfile.write(chunk)
                self.wfile.flush()

        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8', errors='replace')
            self.send_response(e.code)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": True, "status": e.code, "message": error_body}).encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": True, "message": str(e)}).encode())

    def _handle_save(self, data):
        """保存导出文件到本地目录"""
        try:
            import pathlib
            filename = data.get('filename', f'draft_{int(__import__("time").time())}.txt')
            content = data.get('content', '')
            save_dir = data.get('dir', '') or 'D:\\小说\\原文+选项'
            save_dir = os.path.normpath(save_dir)
            os.makedirs(save_dir, exist_ok=True)
            file_path = os.path.join(save_dir, filename)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"success": True, "path": file_path}).encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"success": False, "message": str(e)}).encode())

    def _handle_test(self, endpoint, headers, req_body):
        """非流式代理（测试连接用）"""
        try:
            req = urllib.request.Request(
                endpoint,
                data=req_body.encode('utf-8') if isinstance(req_body, str) else req_body,
                headers=headers,
                method='POST'
            )
            resp = urllib.request.urlopen(req)
            resp_body = resp.read().decode('utf-8', errors='replace')

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(resp_body.encode('utf-8'))

        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8', errors='replace')
            self.send_response(e.code)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(error_body.encode('utf-8'))
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": True, "message": str(e)}).encode())


if __name__ == '__main__':
    server = http.server.HTTPServer(('0.0.0.0', PORT), ProxyHandler)
    print(f'\n  ✅ 生文流水线服务器已启动')
    print(f'  🌐 请访问: http://localhost:{PORT}\n')
    sys.stdout.flush()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
