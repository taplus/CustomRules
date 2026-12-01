# Code with AGI
import os
import urllib.request
import ssl
from datetime import datetime

def time_label():
    now_time = datetime.now()
    formatted_now_time = '# ' + 'Update Time ' + now_time.strftime("%Y-%m-%d %H:%M:%S") + '\n'
    return formatted_now_time

def clean_content(content, exclude_list):
    # 按行分割并处理
    clean_rules={}
    for line in content.splitlines():
        clean_line = line.strip()
        # 过滤掉空行和以 # 开头的注释行
        if not clean_line or clean_line.startswith('#'):
            continue
        if any(x in clean_line for x in exclude_list):
            continue
        # 去掉重复
        if clean_line not in clean_rules:
            clean_rules[clean_line] = None
    return clean_rules

def merge_rules():
    urls = [
        "https://ruleset.skk.moe/Clash/ip/telegram.txt",
        "https://ruleset.skk.moe/Clash/ip/teleproto.txt"
    ]

    exclude_list = [
        "skk.moe"
    ]

    ctx = ssl.create_default_context()
    # 创建一个未验证的 SSL 上下文，防止某些网络环境下报 SSL 证书错误
    # ctx.check_hostname = False
    # ctx.verify_mode = ssl.CERT_NONE

    for url in urls:
        try:
            # 伪装请求头，防止被服务器拒绝
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
            with urllib.request.urlopen(req, context=ctx, timeout=15) as response:
                content = response.read().decode('utf-8')
                clean_rules = clean_content(content, exclude_list)

        except Exception as e:
            print(f"[ERROR] Failed to fetch {url}: {e}")
            continue
    
    output_filename = f"{os.getcwd()}/rulesets/sukka/custom/ip/custom_telegram_ip.yaml"
    # 创建目录
    os.makedirs(os.path.dirname(output_filename), exist_ok=True)

    # 写入 YAML 文件
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(time_label())
            f.write("payload:\n")
            for rule in clean_rules.keys():                
                safe_rule = rule.replace("'", "''")
                f.write(f"  - '{safe_rule}'\n")
        
    except Exception as e:
        print(f"[ERROR] Failed to write file: {e}")
        raise FileExistsError

if __name__ == "__main__":
    merge_rules()
