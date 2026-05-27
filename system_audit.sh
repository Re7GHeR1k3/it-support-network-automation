#!/bin/bash

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
RESET='\033[0m'

clear
echo -e "${BLUE}====================================================================${RESET}"
echo -e "${BLUE}          RE7GHER1K3 AUTOMATED HELP_DESK SYSTEM AUDIT TOOL              ${RESET}"
echo -e "${BLUE}====================================================================${RESET}"
echo -e "Generated on: $(date)"
echo -e "--------------------------------------------------------------------"

# 1. ДИАГНОСТИКА СИСТЕМЫ
echo -e "\n${YELLOW}[+] STAGE 1: OS & Hardware Diagnostics${RESET}"
echo -e "OS Distribution:  $(hostnamectl | grep "Operating System" | cut -d: -f2 | xargs)"
echo -e "Kernel Version:   $(uname -r)"
echo -e "System Uptime:    $(uptime -p)"

# Проверка диска
DISK_USAGE=$(df / | grep / | awk '{print $5}' | sed 's/%//g')
if [ "$DISK_USAGE" -gt 90 ]; then
    echo -e "Disk Space Status: ${RED}CRITICAL (${DISK_USAGE}% used)${RESET}"
else
    echo -e "Disk Space Status: ${GREEN}OK (${DISK_USAGE}% used)${RESET}"
fi

# 2. СЕТЕВАЯ ДИАГНОСТИКА
echo -e "\n${YELLOW}[+] STAGE 2: Network Configuration & Connectivity${RESET}"
echo -e "Local Hostname:   $(hostname)"
echo -e "Internal IP:      $(hostname -I | awk '{print $1}')"

ping -c 1 8.8.8.8 > /bin/null 2>&1
if [ $? -eq 0 ]; then
    echo -e "Internet Access:  ${GREEN}CONNECTED${RESET}"
else
    echo -e "Internet Access:  ${RED}DISCONNECTED${RESET}"
fi

# 3. ПРОВЕРКА ДИРЕКТОРЯ И ПРАВ
echo -e "\n${YELLOW}[+] STAGE 3: User Accounts & System Security${RESET}"
PASSWORD_PERM=$(stat -c "%a" /etc/shadow)
if [ "$PASSWORD_PERM" -eq 000 ] || [ "$PASSWORD_PERM" -eq 600 ]; then
    echo -e "/etc/shadow perms: ${GREEN}SECURE ($PASSWORD_PERM)${RESET}"
else
    echo -e "/etc/shadow perms: ${RED}WEAK PERMISSIONS ($PASSWORD_PERM)${RESET}"
fi

ROOT_USERS=$(awk -F: '$3 == 0 {print $1}' /etc/passwd | xargs)
echo -e "Root Privileged Users: ${RED}$ROOT_USERS${RESET}"
echo -e "\n${BLUE}====================================================================${RESET}"