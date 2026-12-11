#!/usr/bin/env bash
# 文件说明：在服务器上申请并安装 Let's Encrypt 证书（acme.sh），供 nginx 的 HTTPS 使用。
# 用法：bash deploy/setup-tls.sh <邮箱>
#
# 前置：域名 twx.asia / www.twx.asia 已解析到本机，且 80 端口可被外网访问（安全组放行）。
# 证书路径：/etc/nginx/ssl/twx.asia.fullchain.pem、/etc/nginx/ssl/twx.asia.key
# 续期：acme.sh 自带 cron，--install-cert 时已注册 reloadcmd，无需手工干预。

set -euo pipefail

DOMAIN="twx.asia"
WEBROOT="/var/www/myblog"
SSL_DIR="/etc/nginx/ssl"
EMAIL="${1:?用法: bash deploy/setup-tls.sh <邮箱>}"

echo "==> 准备 webroot 目录"
mkdir -p "${WEBROOT}/.well-known/acme-challenge"
mkdir -p "${SSL_DIR}"

echo "==> 安装 acme.sh（已装则跳过）"
if [ ! -x "${HOME}/.acme.sh/acme.sh" ]; then
	curl -fsSL https://get.acme.sh | sh -s email="${EMAIL}"
else
	echo "acme.sh 已存在，跳过安装"
fi
ACME="${HOME}/.acme.sh/acme.sh"

echo "==> 使用 Let's Encrypt 作为默认 CA"
"${ACME}" --set-default-ca --server letsencrypt

echo "==> 签发证书（webroot 验证）"
"${ACME}" --issue -d "${DOMAIN}" -d "www.${DOMAIN}" -w "${WEBROOT}" --keylength ec-256 --force

echo "==> 安装证书到 ${SSL_DIR}"
"${ACME}" --install-cert -d "${DOMAIN}" --ecc \
	--key-file "${SSL_DIR}/${DOMAIN}.key" \
	--fullchain-file "${SSL_DIR}/${DOMAIN}.fullchain.pem" \
	--reloadcmd "systemctl reload nginx"

chmod 600 "${SSL_DIR}/${DOMAIN}.key"
ls -l "${SSL_DIR}"

echo "==> 完成。证书到期前 acme.sh 会自动续期（cron），续期后自动 reload nginx。"
