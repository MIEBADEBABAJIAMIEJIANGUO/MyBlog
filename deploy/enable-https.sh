#!/usr/bin/env bash
# 文件说明：在服务器上切换到 HTTPS 配置并做本机自检（避免在命令行里嵌套引号）。
# 用法：bash /opt/myblog/deploy/enable-https.sh

set -euo pipefail

echo '==> 切换 nginx 配置'
cp /opt/myblog/deploy/nginx-domain.conf /etc/nginx/sites-available/myblog
nginx -t
systemctl reload nginx
sleep 1

echo '==> 本机自检（80 / 443）'
curl -sS -o /dev/null -w 'https://127.0.0.1/        -> %{http_code}\n' -k https://127.0.0.1/
curl -sS -o /dev/null -w 'http://127.0.0.1/         -> %{http_code} (期望 301)\n' http://127.0.0.1/

echo '==> 证书信息'
openssl x509 -in /etc/nginx/ssl/twx.asia.fullchain.pem -noout -subject -dates -ext subjectAltName

echo '==> 监听端口'
ss -lntp | grep -E ':(80|443) ' || true
