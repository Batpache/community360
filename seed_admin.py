"""
Creación del contenedor 'cuentas_acceso' en Azure Cosmos DB y alta del usuario evaluador.
"""
import os
import datetime
import bcrypt
from azure.cosmos import CosmosClient, PartitionKey

AZURE_URI = os.getenv("AZURE_COSMOS_URI", "https://batpache.documents.azure.com:443/")
AZURE_KEY = os.getenv("AZURE_COSMOS_KEY", "QEyltuf58yFbqOyRjxh6osYxxLs121niuy3FbjPcfwle9zzSsJxclk5oWPRURxp4CTXwRvjVXFKkACDbzTw32g==")

DATABASE_NAME = "Community360"
CONTAINER_AUTH = "cuentas_acceso"

def seed_admin_user():
    print(f"[*] Conectando a Azure Cosmos DB: {AZURE_URI}")
    client = CosmosClient(AZURE_URI, credential=AZURE_KEY)
    database = client.get_database_client(DATABASE_NAME)

    # Crear contenedor cuentas_acceso con partition key '/usuario' (o '/id')
    # Usaremos '/id' o '/usuario'. Como el login busca por usuario, '/usuario' es ideal
    print(f"[*] Creando o verificando contenedor '{CONTAINER_AUTH}' con PartitionKey '/usuario'...")
    container = database.create_container_if_not_exists(
        id=CONTAINER_AUTH,
        partition_key=PartitionKey(path="/usuario")
    )
    print(f"[OK] Contenedor '{CONTAINER_AUTH}' listo.")

    # Generar hash seguro con bcrypt
    raw_password = "lizandr0_reye$"
    hashed_password = bcrypt.hashpw(raw_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    admin_doc = {
        "id": "USR-LIZANDRO-01",
        "usuario": "lizandro.reyes",
        "correo": "lizandro.reyes@utmetropolitana.edu.mx",
        "contrasena_hash": hashed_password,
        "nombre_completo": "Lizandro Israel Reyes Castillo",
        "rol": "admin",
        "activo": True,
        "fecha_creacion": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    }

    print(f"[*] Registrando usuario evaluador: '{admin_doc['usuario']}' ({admin_doc['correo']})...")
    container.upsert_item(admin_doc)
    print("[OK] Usuario evaluador registrado exitosamente en Azure Cosmos DB.")

    # Verificar lectura
    item = container.read_item(item="USR-LIZANDRO-01", partition_key="lizandro.reyes")
    print(f"[VERIFICACIÓN] Usuario recuperado: {item['usuario']}, rol: {item['rol']}, activo: {item['activo']}")

if __name__ == "__main__":
    seed_admin_user()
