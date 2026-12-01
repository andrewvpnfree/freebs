import base64
import os
import requests


def fetch_clean_configs(owner, repo, filepath, branch="master"):
    """Скачивает файл через официальный Public API GitVerse с авторизацией."""
    try:
        token = "87ff6cab82df6685e7af4ff1af271d899fa856c1"
        api_url = f"https://api.gitverse.ru/repos/{owner}/{repo}/contents/{filepath}?ref={branch}"
        
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.gitverse.object+json;version=latest",
            "User-Agent": "Mozilla/5.0"
        }

        print(f"Запрос данных через API: {api_url}...")
        response = requests.get(api_url, headers=headers, timeout=15)

        if response.status_code != 200:
            print(f"Ошибка загрузки: статус {response.status_code}")
            print(f"Ответ сервера: {response.text[:300]}")
            return []

        data = response.json()
        encoded_content = data.get("content", "")
        
        if not encoded_content:
            print("Ошибка: поле content пустое в ответе API.")
            return []

        # Декодируем содержимое файла из Base64 в обычный текст
        decoded_text = base64.b64decode(encoded_content).decode("utf-8", errors="ignore")
        lines = decoded_text.splitlines()
        clean_lines = []

        for line in lines:
            stripped = line.strip()
            # Пропускаем пустые строки и служебные строки (начинаются с #)
            if not stripped or stripped.startswith("#"):
                continue
            clean_lines.append(stripped)

        return clean_lines

    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return []


if __name__ == "__main__":
    # Параметры нужного файла из ссылки ru-wbl/wl/raw/branch/master/RosTun/utf-8_gen.txt
    configs = fetch_clean_configs(
        owner="ru-wbl",
        repo="wl",
        filepath="RosTun/utf-8_gen.txt",
        branch="master"
    )

    # Сохраняем результат в файл extracted_keys.txt
    with open("extracted_keys.txt", "w", encoding="utf-8") as f:
        if configs:
            f.write("\n".join(configs) + "\n")
            print(f"[+] Успешно сохранено чистых конфигураций: {len(configs)}")
        else:
            f.write("")
            print("[-] Конфигурации не найдены или произошла ошибка.")
