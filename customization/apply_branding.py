
from pathlib import Path

APP_NAME = "RSouzaRemote"
SERVER = "remote.rsouzati.com.br"
PUBLIC_KEY = "BYiIZbv5rT8TGJg3C1RL8LeGQYZgQuwx5QL1iFj9pto="

path = Path("libs/hbb_common/src/config.rs")

if not path.is_file():
    raise SystemExit("ERRO: config.rs nao encontrado")

content = path.read_text(encoding="utf-8")

replacements = [
    (
        'pub static ref APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned());',
        f'pub static ref APP_NAME: RwLock<String> = RwLock::new("{APP_NAME}".to_owned());'
    ),
    (
        'pub static ref PROD_RENDEZVOUS_SERVER: RwLock<String> = RwLock::new("".to_owned());',
        f'pub static ref PROD_RENDEZVOUS_SERVER: RwLock<String> = RwLock::new("{SERVER}".to_owned());'
    ),
    (
        'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
        f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{SERVER}"];'
    ),
    (
        'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
        f'pub const RS_PUB_KEY: &str = "{PUBLIC_KEY}";'
    ),
]

for old, new in replacements:
    if content.count(old) != 1:
        raise SystemExit(f"ERRO: configuracao inesperada: {old}")
    content = content.replace(old, new, 1)

path.write_text(content, encoding="utf-8")

print("RSouza Remote - Branding aplicado")
print(f"Aplicativo: {APP_NAME}")
print(f"Servidor: {SERVER}")
print("Chave publica configurada")
print("Personalizacao concluida com sucesso")
