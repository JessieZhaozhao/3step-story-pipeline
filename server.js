/**
 * 三步式生文流水线 - 本地代理服务器
 * 解决浏览器直接访问 file:// 时的 CORS 限制
 * 同时代理 LLM API 请求，避免浏览器跨域问题
 *
 * 使用方式：
 *   node server.js
 *   然后访问 http://localhost:8787
 */

const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 8787;
const INDEX_HTML = path.join(__dirname, 'index.html');

const server = http.createServer(async (req, res) => {
  // ── 健康检查 ──
  if (req.method === 'GET' && req.url === '/api/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'ok', uptime: process.uptime(), timestamp: Date.now() }));
    return;
  }

  // ── 代理 LLM API 请求 ──
  if (req.method === 'POST' && req.url === '/api/proxy') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', async () => {
      try {
        const { endpoint, headers, body: reqBody } = JSON.parse(body);

        const apiRes = await fetch(endpoint, {
          method: 'POST',
          headers,
          body: reqBody
        });

        if (!apiRes.ok) {
          const errText = await apiRes.text();
          res.writeHead(apiRes.status, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ error: true, status: apiRes.status, message: errText }));
          return;
        }

        // 流式转发
        res.writeHead(200, {
          'Content-Type': 'text/event-stream',
          'Cache-Control': 'no-cache',
          'Connection': 'keep-alive'
        });

        const reader = apiRes.body.getReader();
        const decoder = new TextDecoder();

        try {
          while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            res.write(decoder.decode(value, { stream: true }));
          }
        } catch (e) {
          // 客户端断开连接
        }
        res.end();
      } catch (e) {
        res.writeHead(500, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: true, message: e.message }));
      }
    });
    return;
  }

  // ── 非流式代理（测试连接用）──
  if (req.method === 'POST' && req.url === '/api/test') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', async () => {
      try {
        const { endpoint, headers, body: reqBody } = JSON.parse(body);

        const apiRes = await fetch(endpoint, {
          method: 'POST',
          headers,
          body: reqBody
        });

        const resText = await apiRes.text();
        res.writeHead(apiRes.status, { 'Content-Type': 'application/json' });
        res.end(resText);
      } catch (e) {
        res.writeHead(500, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: true, message: e.message }));
      }
    });
    return;
  }

  // ── 保存导出文件到本地目录 ──
  if (req.method === 'POST' && req.url === '/api/save') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', () => {
      try {
        const { filename, content, dir } = JSON.parse(body);
        const saveDir = dir || 'D:\\小说\\原文+选项';
        // 确保目录存在
        if (!fs.existsSync(saveDir)) {
          fs.mkdirSync(saveDir, { recursive: true });
        }
        const filePath = path.join(saveDir, filename);
        fs.writeFileSync(filePath, content, 'utf-8');
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ success: true, path: filePath }));
      } catch (e) {
        res.writeHead(500, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ success: false, message: e.message }));
      }
    });
    return;
  }

  // ── 静态文件（index.html）──
  if (req.url === '/' || req.url === '/index.html') {
    try {
      const html = fs.readFileSync(INDEX_HTML, 'utf-8');
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      res.end(html);
    } catch (e) {
      res.writeHead(404);
      res.end('Not found');
    }
    return;
  }

  res.writeHead(404);
  res.end('Not found');
});

// 全局异常处理，防止进程崩溃
process.on('uncaughtException', (err) => {
  console.error('[uncaughtException]', err.message);
});
process.on('unhandledRejection', (err) => {
  console.error('[unhandledRejection]', err);
});

server.listen(PORT, () => {
  console.log(`\n  ✅ 生文流水线服务器已启动`);
  console.log(`  🌐 请访问: http://localhost:${PORT}\n`);
});
