"""
ETL COMMUNITY 360 - FASE 2: LIMPIEZA, PROCESAMIENTO Y CARGA EN AZURE COSMOS DB
Autor: William Marco Manuel Bacab López
Materia: Bases de Datos en la Nube
Universidad Tecnológica Metropolitana (UTM)
Fecha: Noviembre 2026

Este script implementa las 8 fases requeridas por el proyecto:
1. Eliminación de registros duplicados.
2. Normalización de valores vacíos y nulos.
3. Estandarización de fechas, categorías y formatos.
4. Validación estricta de tipos de datos.
5. Verificación de integridad referencial (aislamiento de registros huérfanos a cuarentena).
6. Cumplimiento de privacidad: Eliminación de datos geográficos para usuarios sin consentimiento.
7. Exportación local de datasets depurados para auditoría.
8. Aprovisionamiento y carga masiva en Azure Cosmos DB for NoSQL con bitácora de auditoría.
"""

import os
import sys
import csv
import json
import uuid
import datetime
from azure.cosmos import CosmosClient, PartitionKey, exceptions

# ==============================================================================
# CONFIGURACIÓN Y PARÁMETROS DE CONEXIÓN
# ==============================================================================
AZURE_URI = os.getenv("AZURE_COSMOS_URI", "https://batpache.documents.azure.com:443/")
AZURE_KEY = os.getenv("AZURE_COSMOS_KEY", "QEyltuf58yFbqOyRjxh6osYxxLs121niuy3FbjPcfwle9zzSsJxclk5oWPRURxp4CTXwRvjVXFKkACDbzTw32g==")

DATABASE_NAME = "Community360"
CONTAINER_USUARIOS = "usuarios"
CONTAINER_INTERACCIONES = "interacciones"
CONTAINER_CUARENTENA = "cuarentena_interacciones"
CONTAINER_BITACORA = "bitacora_carga"

DIR_DEPURADOS = "datos_depurados"

FILE_USUARIOS_RAW = "comunidad_virtual_usuarios.csv"
FILE_INTERACCIONES_RAW = "comunidad_virtual_interacciones_1000.csv"


# ==============================================================================
# FUNCIONES AUXILIARES DE PARSEO Y FORMATEO
# ==============================================================================
def parse_date_dmy_to_iso(date_str):
    """Convierte fecha DD/MM/AAAA a AAAA-MM-DD"""
    if not date_str:
        return None
    date_str = str(date_str).strip()
    try:
        dt = datetime.datetime.strptime(date_str, "%d/%m/%Y")
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        try:
            dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            return None


def parse_timestamp_iso(ts_str):
    """Estandariza timestamp a ISO 8601 UTC (AAAA-MM-DDTHH:MM:SSZ)"""
    if not ts_str:
        return None
    ts_str = str(ts_str).strip()
    if ts_str.endswith("Z"):
        return ts_str
    try:
        dt = datetime.datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        return ts_str


# ==============================================================================
# CLASE PRINCIPAL DEL PROCESO ETL
# ==============================================================================
class Community360ETL:
    def __init__(self, uri=AZURE_URI, key=AZURE_KEY):
        self.uri = uri
        self.key = key
        self.execution_id = str(uuid.uuid4())
        self.execution_timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        # Datasets
        self.raw_users = []
        self.raw_interactions = []

        self.clean_users = []
        self.clean_interactions = []
        self.quarantine_interactions = []

        # Métricas para bitácora y auditoría
        self.stats = {
            "usuarios": {
                "recibidos": 0,
                "duplicados_eliminados": 0,
                "nulos_normalizados": 0,
                "transformados": 0,
                "sin_consentimiento": 0,
                "con_consentimiento": 0,
                "aceptados": 0,
                "rechazados": 0
            },
            "interacciones": {
                "recibidos": 0,
                "duplicados_eliminados": 0,
                "nulos_normalizados": 0,
                "transformados": 0,
                "validas_referenciadas": 0,
                "huerfanas_cuarentena": 0,
                "aceptados": 0,
                "rechazados": 0
            }
        }

    # --------------------------------------------------------------------------
    # CARGA INICIAL DE DATOS
    # --------------------------------------------------------------------------
    def read_raw_files(self):
        print("\n" + "="*80)
        print(">> LEYENDO ARCHIVOS FUENTE")
        print("="*80)

        # 1. Leer Usuarios
        with open(FILE_USUARIOS_RAW, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            self.raw_users = list(reader)
        self.stats["usuarios"]["recibidos"] = len(self.raw_users)
        print(f"[*] Archivo usuarios ({FILE_USUARIOS_RAW}): {len(self.raw_users)} registros leídos.")

        # 2. Leer Interacciones
        with open(FILE_INTERACCIONES_RAW, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.raw_interactions = list(reader)
        self.stats["interacciones"]["recibidos"] = len(self.raw_interactions)
        print(f"[*] Archivo interacciones ({FILE_INTERACCIONES_RAW}): {len(self.raw_interactions)} registros leídos.")

    # --------------------------------------------------------------------------
    # ETAPAS 1 A 6: LIMPIEZA, NORMALIZACIÓN, ESTANDARIZACIÓN, TIPADO Y PRIVACIDAD
    # --------------------------------------------------------------------------
    def process_data(self):
        print("\n" + "="*80)
        print(">> EJECUTANDO ETAPAS 1 A 6 DE PROCESAMIENTO Y LIMPIEZA")
        print("="*80)

        # ----------------------------------------------------------------------
        # ETAPA 1: ELIMINACIÓN DE REGISTROS DUPLICADOS
        # ----------------------------------------------------------------------
        print("\n[Etapa 1] Detección y eliminación de duplicados...")
        seen_user_ids = set()
        seen_aliases = set()
        unique_users = []

        for row in self.raw_users:
            u_id = row.get("id_usuario", "").strip()
            alias = row.get("alias", "").strip()
            if u_id in seen_user_ids or alias in seen_aliases:
                self.stats["usuarios"]["duplicados_eliminados"] += 1
                continue
            seen_user_ids.add(u_id)
            seen_aliases.add(alias)
            unique_users.append(row)

        seen_interaction_ids = set()
        unique_interactions = []
        for row in self.raw_interactions:
            i_id = row.get("id_interaccion", "").strip()
            if i_id in seen_interaction_ids:
                self.stats["interacciones"]["duplicados_eliminados"] += 1
                continue
            seen_interaction_ids.add(i_id)
            unique_interactions.append(row)

        print(f"    - Duplicados eliminados en usuarios: {self.stats['usuarios']['duplicados_eliminados']}")
        print(f"    - Duplicados eliminados en interacciones: {self.stats['interacciones']['duplicados_eliminados']}")

        # ----------------------------------------------------------------------
        # ETAPAS 2, 3, 4, 6: PROCESAMIENTO DE USUARIOS
        # ----------------------------------------------------------------------
        print("\n[Etapas 2, 3, 4, 6] Limpieza, tipado y aplicación de privacidad en usuarios...")
        valid_user_ids_set = set()

        for u in unique_users:
            # Etapa 3: Estandarización de identificadores y alias
            u_id = u["id_usuario"].strip()
            alias = u["alias"].strip()

            # Etapa 3: Estandarización de fechas
            fecha_ingreso = parse_date_dmy_to_iso(u["fecha_ingreso"])
            ultima_actividad = parse_date_dmy_to_iso(u["ultima_actividad"])

            # Etapa 4: Validación y tipado de booleanos y categóricos
            es_artista = True if str(u["es_artista"]).strip() in ["1", "true", "True", "si", "Si"] else False
            
            consentimiento_str = str(u["consentimiento_datos"]).strip().lower()
            consentimiento = consentimiento_str in ["si", "true", "1", "yes"]

            # Etapa 4: Validación estricta de métricas numéricas
            mensajes_30d = int(u["mensajes_30d"]) if u.get("mensajes_30d") else 0
            reacciones_30d = int(u["reacciones_30d"]) if u.get("reacciones_30d") else 0
            eventos_asistidos = int(u["eventos_asistidos"]) if u.get("eventos_asistidos") else 0
            comisiones_compradas = int(u["comisiones_compradas"]) if u.get("comisiones_compradas") else 0
            sentimiento_promedio = float(u["sentimiento_promedio"]) if u.get("sentimiento_promedio") else 0.0

            # Normalización de rangos numéricos
            assert 0 <= mensajes_30d, "Mensajes no puede ser negativo"
            assert -1.0 <= sentimiento_promedio <= 1.0, "Sentimiento fuera de rango"

            user_doc = {
                "id": u_id,
                "alias": alias,
                "fecha_ingreso": fecha_ingreso,
                "rango_edad": u["rango_edad"].strip(),
                "especie_fursona": u["especie_fursona"].strip(),
                "interes_principal": u["interes_principal"].strip(),
                "plataforma_principal": u["plataforma_principal"].strip(),
                "es_artista": es_artista,
                "metricas_30d": {
                    "mensajes": mensajes_30d,
                    "reacciones": reacciones_30d,
                    "eventos_asistidos": eventos_asistidos,
                    "comisiones_compradas": comisiones_compradas,
                    "sentimiento_promedio": round(sentimiento_promedio, 4)
                },
                "ultima_actividad": ultima_actividad,
                "estatus": u["estatus"].strip().lower(),
                "consentimiento_datos": consentimiento
            }

            # ETAPA 6: REGLA DE PRIVACIDAD GEOGRÁFICA
            if consentimiento:
                self.stats["usuarios"]["con_consentimiento"] += 1
                
                # Etapa 2: Normalización de valores vacíos en latitud/longitud
                lat_raw = u.get("latitud", "").strip()
                lon_raw = u.get("longitud", "").strip()
                lat_val = float(lat_raw) if lat_raw else None
                lon_val = float(lon_raw) if lon_raw else None

                if lat_val is None or lon_val is None:
                    self.stats["usuarios"]["nulos_normalizados"] += 1

                user_doc["ubicacion"] = {
                    "pais": u.get("pais", "").strip(),
                    "estado": u.get("estado", "").strip(),
                    "ciudad": u.get("ciudad", "").strip(),
                    "zona_horaria": u.get("zona_horaria", "").strip(),
                    "latitud": lat_val,
                    "longitud": lon_val
                }
            else:
                # Consentimiento negativo: DEPURACIÓN ESTRICTA
                # No se incluye ningún atributo de ubicación geográfica
                self.stats["usuarios"]["sin_consentimiento"] += 1
                # Se eliminan ciudad, coordenadas, estado, país y zona horaria
                # El subdocumento 'ubicacion' se omite por completo del JSON

            self.stats["usuarios"]["transformados"] += 1
            self.stats["usuarios"]["aceptados"] += 1
            valid_user_ids_set.add(u_id)
            self.clean_users.append(user_doc)

        print(f"    - Total usuarios aceptados y transformados: {len(self.clean_users)}")
        print(f"    - Usuarios con consentimiento de ubicación: {self.stats['usuarios']['con_consentimiento']}")
        print(f"    - Usuarios SIN consentimiento (geolocalización purgada): {self.stats['usuarios']['sin_consentimiento']}")
        print(f"    - Casos con coordenadas nulas normalizadas: {self.stats['usuarios']['nulos_normalizados']}")

        # ----------------------------------------------------------------------
        # ETAPAS 2, 3, 4, 5: PROCESAMIENTO E INTEGRIDAD REFERENCIAL EN INTERACCIONES
        # ----------------------------------------------------------------------
        print("\n[Etapas 2, 3, 4, 5] Limpieza, tipado y validación referencial en interacciones...")

        for row in unique_interactions:
            i_id = row["id_interaccion"].strip()
            user_ref = row["id_usuario"].strip()
            tipo = row["tipo"].strip().lower()

            # Etapa 2: Normalización de texto en reacciones
            raw_text = row.get("texto")
            if tipo == "reaccion" or not raw_text or str(raw_text).strip() in ["", "None", "null"]:
                texto_normalizado = None
                self.stats["interacciones"]["nulos_normalizados"] += 1
            else:
                texto_normalizado = str(raw_text).strip()

            # Etapa 3: Separación de campo multivaluado 'etiquetas'
            raw_etiquetas = row.get("etiquetas")
            if raw_etiquetas and str(raw_etiquetas).strip() not in ["", "None", "null"]:
                etiquetas_list = [et.strip().lower() for et in str(raw_etiquetas).split("|") if et.strip()]
            else:
                etiquetas_list = None
                self.stats["interacciones"]["nulos_normalizados"] += 1

            # Etapa 3 & 4: Estandarización de timestamp y tipado numérico
            timestamp_iso = parse_timestamp_iso(row["timestamp"])
            sentimiento = float(row["sentimiento"]) if row.get("sentimiento") else 0.0
            reacciones_recibidas = int(row["reacciones_recibidas"]) if row.get("reacciones_recibidas") else 0

            # Documento base de interacción limpia
            interaction_doc = {
                "id": i_id,
                "id_usuario": user_ref,
                "timestamp": timestamp_iso,
                "canal": row.get("canal", "").strip(),
                "tipo": tipo,
                "tema": row.get("tema", "").strip().lower(),
                "sentimiento": round(sentimiento, 4),
                "idioma": row.get("idioma", "es").strip().lower(),
                "dispositivo": row.get("dispositivo", "").strip(),
                "reacciones_recibidas": reacciones_recibidas
            }
            if texto_normalizado is not None:
                interaction_doc["texto"] = texto_normalizado
            if etiquetas_list is not None and len(etiquetas_list) > 0:
                interaction_doc["etiquetas"] = etiquetas_list

            self.stats["interacciones"]["transformados"] += 1

            # ETAPA 5: VERIFICACIÓN DE INTEGRIDAD REFERENCIAL
            if user_ref in valid_user_ids_set:
                self.clean_interactions.append(interaction_doc)
                self.stats["interacciones"]["validas_referenciadas"] += 1
                self.stats["interacciones"]["aceptados"] += 1
            else:
                # Registro huérfano: Aislar en colección de cuarentena
                quarantine_doc = {
                    "id": f"Q-{i_id}",
                    "motivo_rechazo": "usuario_inexistente",
                    "id_usuario_referido": user_ref,
                    "fecha_carga": self.execution_timestamp,
                    "archivo_origen": FILE_INTERACCIONES_RAW,
                    # Copia del registro tal como llegó pero eliminando datos geográficos por seguridad
                    "registro_original": {
                        "id_interaccion": i_id,
                        "id_usuario": user_ref,
                        "timestamp": row.get("timestamp"),
                        "canal": row.get("canal"),
                        "tipo": row.get("tipo"),
                        "texto": row.get("texto"),
                        "tema": row.get("tema"),
                        "sentimiento": row.get("sentimiento"),
                        "dispositivo": row.get("dispositivo"),
                        "reacciones_recibidas": row.get("reacciones_recibidas"),
                        "etiquetas": row.get("etiquetas")
                    }
                }
                self.quarantine_interactions.append(quarantine_doc)
                self.stats["interacciones"]["huerfanas_cuarentena"] += 1
                self.stats["interacciones"]["rechazados"] += 1

        print(f"    - Interacciones válidas (integridad referencial OK): {len(self.clean_interactions)}")
        print(f"    - Interacciones huérfanas enviadas a CUARENTENA: {len(self.quarantine_interactions)}")
        print(f"    - Valores nulos o vacíos normalizados en interacciones: {self.stats['interacciones']['nulos_normalizados']}")

    # --------------------------------------------------------------------------
    # ETAPA 7: EXPORTACIÓN LOCAL DE DATASETS DEPURADOS
    # --------------------------------------------------------------------------
    def export_clean_files(self):
        print("\n" + "="*80)
        print(">> ETAPA 7: GENERACIÓN Y EXPORTACIÓN LOCAL DE DATASETS DEPURADOS")
        print("="*80)
        os.makedirs(DIR_DEPURADOS, exist_ok=True)

        # 1. Usuarios depurados (JSON)
        path_users_json = os.path.join(DIR_DEPURADOS, "usuarios_depurados.json")
        with open(path_users_json, "w", encoding="utf-8") as f:
            json.dump(self.clean_users, f, indent=2, ensure_ascii=False)
        print(f"[+] Exportado: {path_users_json} ({len(self.clean_users)} registros)")

        # 2. Usuarios depurados (CSV)
        path_users_csv = os.path.join(DIR_DEPURADOS, "usuarios_depurados.csv")
        with open(path_users_csv, "w", newline="", encoding="utf-8") as f:
            fieldnames = [
                "id", "alias", "fecha_ingreso", "rango_edad", "especie_fursona",
                "interes_principal", "plataforma_principal", "es_artista",
                "mensajes_30d", "reacciones_30d", "eventos_asistidos",
                "comisiones_compradas", "sentimiento_promedio", "ultima_actividad",
                "estatus", "consentimiento_datos", "pais", "estado", "ciudad",
                "latitud", "longitud", "zona_horaria"
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for u in self.clean_users:
                row = {
                    "id": u["id"],
                    "alias": u["alias"],
                    "fecha_ingreso": u["fecha_ingreso"],
                    "rango_edad": u["rango_edad"],
                    "especie_fursona": u["especie_fursona"],
                    "interes_principal": u["interes_principal"],
                    "plataforma_principal": u["plataforma_principal"],
                    "es_artista": u["es_artista"],
                    "mensajes_30d": u["metricas_30d"]["mensajes"],
                    "reacciones_30d": u["metricas_30d"]["reacciones"],
                    "eventos_asistidos": u["metricas_30d"]["eventos_asistidos"],
                    "comisiones_compradas": u["metricas_30d"]["comisiones_compradas"],
                    "sentimiento_promedio": u["metricas_30d"]["sentimiento_promedio"],
                    "ultima_actividad": u["ultima_actividad"],
                    "estatus": u["estatus"],
                    "consentimiento_datos": u["consentimiento_datos"]
                }
                if "ubicacion" in u:
                    row["pais"] = u["ubicacion"]["pais"]
                    row["estado"] = u["ubicacion"]["estado"]
                    row["ciudad"] = u["ubicacion"]["ciudad"]
                    row["latitud"] = u["ubicacion"]["latitud"]
                    row["longitud"] = u["ubicacion"]["longitud"]
                    row["zona_horaria"] = u["ubicacion"]["zona_horaria"]
                else:
                    row["pais"] = ""
                    row["estado"] = ""
                    row["ciudad"] = ""
                    row["latitud"] = ""
                    row["longitud"] = ""
                    row["zona_horaria"] = ""
                writer.writerow(row)
        print(f"[+] Exportado: {path_users_csv} ({len(self.clean_users)} registros)")

        # 3. Interacciones depuradas (JSON)
        path_inter_json = os.path.join(DIR_DEPURADOS, "interacciones_depuradas.json")
        with open(path_inter_json, "w", encoding="utf-8") as f:
            json.dump(self.clean_interactions, f, indent=2, ensure_ascii=False)
        print(f"[+] Exportado: {path_inter_json} ({len(self.clean_interactions)} registros)")

        # 4. Interacciones depuradas (CSV)
        path_inter_csv = os.path.join(DIR_DEPURADOS, "interacciones_depuradas.csv")
        with open(path_inter_csv, "w", newline="", encoding="utf-8") as f:
            fieldnames = [
                "id", "id_usuario", "timestamp", "canal", "tipo",
                "texto", "tema", "sentimiento", "idioma", "dispositivo",
                "reacciones_recibidas", "etiquetas"
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for i in self.clean_interactions:
                row = {
                    "id": i["id"],
                    "id_usuario": i["id_usuario"],
                    "timestamp": i["timestamp"],
                    "canal": i["canal"],
                    "tipo": i["tipo"],
                    "texto": i.get("texto", ""),
                    "tema": i["tema"],
                    "sentimiento": i["sentimiento"],
                    "idioma": i["idioma"],
                    "dispositivo": i["dispositivo"],
                    "reacciones_recibidas": i["reacciones_recibidas"],
                    "etiquetas": "|".join(i.get("etiquetas", [])) if "etiquetas" in i else ""
                }
                writer.writerow(row)
        print(f"[+] Exportado: {path_inter_csv} ({len(self.clean_interactions)} registros)")

        # 5. Cuarentena (JSON)
        path_quarantine_json = os.path.join(DIR_DEPURADOS, "cuarentena_interacciones.json")
        with open(path_quarantine_json, "w", encoding="utf-8") as f:
            json.dump(self.quarantine_interactions, f, indent=2, ensure_ascii=False)
        print(f"[+] Exportado: {path_quarantine_json} ({len(self.quarantine_interactions)} registros)")

        # 6. Cuarentena (CSV)
        path_quarantine_csv = os.path.join(DIR_DEPURADOS, "cuarentena_interacciones.csv")
        with open(path_quarantine_csv, "w", newline="", encoding="utf-8") as f:
            fieldnames = ["id", "motivo_rechazo", "id_usuario_referido", "fecha_carga", "archivo_origen", "tipo", "canal", "tema"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for q in self.quarantine_interactions:
                orig = q.get("registro_original", {})
                writer.writerow({
                    "id": q["id"],
                    "motivo_rechazo": q["motivo_rechazo"],
                    "id_usuario_referido": q["id_usuario_referido"],
                    "fecha_carga": q["fecha_carga"],
                    "archivo_origen": q["archivo_origen"],
                    "tipo": orig.get("tipo", ""),
                    "canal": orig.get("canal", ""),
                    "tema": orig.get("tema", "")
                })
        print(f"[+] Exportado: {path_quarantine_csv} ({len(self.quarantine_interactions)} registros)")

        # 7. Bitácora de ejecución (JSON)
        bitacora_docs = self.generate_bitacora_docs()
        path_bitacora_json = os.path.join(DIR_DEPURADOS, "bitacora_carga.json")
        with open(path_bitacora_json, "w", encoding="utf-8") as f:
            json.dump(bitacora_docs, f, indent=2, ensure_ascii=False)
        print(f"[+] Exportado: {path_bitacora_json} (Bitácora de auditoría)")

    def generate_bitacora_docs(self):
        """Genera los registros para la colección bitacora_carga"""
        b_users = {
            "id": f"LOG-USUARIOS-{self.execution_id[:8]}",
            "fecha_ejecucion": self.execution_timestamp,
            "archivo": FILE_USUARIOS_RAW,
            "registros_recibidos": self.stats["usuarios"]["recibidos"],
            "registros_aceptados": self.stats["usuarios"]["aceptados"],
            "registros_transformados": self.stats["usuarios"]["transformados"],
            "registros_rechazados": self.stats["usuarios"]["rechazados"],
            "duplicados_eliminados": self.stats["usuarios"]["duplicados_eliminados"],
            "detalle": {
                "usuarios_con_consentimiento": self.stats["usuarios"]["con_consentimiento"],
                "usuarios_sin_consentimiento": self.stats["usuarios"]["sin_consentimiento"],
                "coordenadas_normalizadas": self.stats["usuarios"]["nulos_normalizados"]
            }
        }

        b_inter = {
            "id": f"LOG-INTERACCIONES-{self.execution_id[:8]}",
            "fecha_ejecucion": self.execution_timestamp,
            "archivo": FILE_INTERACCIONES_RAW,
            "registros_recibidos": self.stats["interacciones"]["recibidos"],
            "registros_aceptados": self.stats["interacciones"]["aceptados"],
            "registros_transformados": self.stats["interacciones"]["transformados"],
            "registros_rechazados": self.stats["interacciones"]["rechazados"],
            "duplicados_eliminados": self.stats["interacciones"]["duplicados_eliminados"],
            "detalle": {
                "interacciones_validas": self.stats["interacciones"]["validas_referenciadas"],
                "interacciones_cuarentena": self.stats["interacciones"]["huerfanas_cuarentena"],
                "nulos_normalizados": self.stats["interacciones"]["nulos_normalizados"]
            }
        }
        return [b_users, b_inter]

    # --------------------------------------------------------------------------
    # ETAPA 8: APROVISIONAMIENTO Y CARGA EN AZURE COSMOS DB
    # --------------------------------------------------------------------------
    def upload_to_cosmos(self):
        print("\n" + "="*80)
        print(">> ETAPA 8: APROVISIONAMIENTO Y CARGA EN AZURE COSMOS DB")
        print("="*80)
        print(f"[*] Conectando a Endpoint: {self.uri}")

        client = CosmosClient(self.uri, credential=self.key)

        # 1. Crear Base de Datos con Rendimiento Compartido de 400 RU/s
        print(f"[*] Creando o verificando Base de Datos: '{DATABASE_NAME}' (Throughput: 400 RU/s)...")
        database = client.create_database_if_not_exists(id=DATABASE_NAME, offer_throughput=400)
        print(f"[OK] Base de Datos '{DATABASE_NAME}' lista.")

        # 2. Crear Contenedores según el Modelo Diseñado
        containers_config = [
            (CONTAINER_USUARIOS, "/id"),
            (CONTAINER_INTERACCIONES, "/id_usuario"),
            (CONTAINER_BITACORA, "/archivo")
        ]

        containers = {}
        for c_name, pk_path in containers_config:
            print(f"[*] Creando o verificando contenedor '{c_name}' con Partition Key '{pk_path}'...")
            cont = database.create_container_if_not_exists(
                id=c_name,
                partition_key=PartitionKey(path=pk_path)
            )
            containers[c_name] = cont
            print(f"[OK] Contenedor '{c_name}' aprovisionado correctamente.")

        # 3. Carga de Usuarios
        print(f"\n[*] Insertando {len(self.clean_users)} documentos en '{CONTAINER_USUARIOS}'...")
        cont_u = containers[CONTAINER_USUARIOS]
        u_count = 0
        for doc in self.clean_users:
            cont_u.upsert_item(doc)
            u_count += 1
            if u_count % 200 == 0 or u_count == len(self.clean_users):
                print(f"    - Progreso usuarios: {u_count}/{len(self.clean_users)}")
        print(f"[OK] Carga finalizada en '{CONTAINER_USUARIOS}': {u_count} documentos.")

        # 4. Carga de Interacciones Válidas
        print(f"\n[*] Insertando {len(self.clean_interactions)} documentos en '{CONTAINER_INTERACCIONES}'...")
        cont_i = containers[CONTAINER_INTERACCIONES]
        i_count = 0
        for doc in self.clean_interactions:
            cont_i.upsert_item(doc)
            i_count += 1
            if i_count % 50 == 0 or i_count == len(self.clean_interactions):
                print(f"    - Progreso interacciones: {i_count}/{len(self.clean_interactions)}")
        print(f"[OK] Carga finalizada en '{CONTAINER_INTERACCIONES}': {i_count} documentos.")

        # 5. Carga de Bitácora
        print(f"\n[*] Registrando bitácora de auditoría en '{CONTAINER_BITACORA}'...")
        cont_b = containers[CONTAINER_BITACORA]
        bitacora_docs = self.generate_bitacora_docs()
        for doc in bitacora_docs:
            cont_b.upsert_item(doc)
        print(f"[OK] Bitácora registrada: {len(bitacora_docs)} entradas de ejecución.")

        # 7. Consultas de Verificación y Auditoría
        self.verify_cosmos_data(database, containers)

    # --------------------------------------------------------------------------
    # VERIFICACIÓN DE AUDITORÍA Y CUMPLIMIENTO EN COSMOS DB
    # --------------------------------------------------------------------------
    def verify_cosmos_data(self, database, containers):
        print("\n" + "="*80)
        print(">> VERIFICACIÓN DE AUDITORÍA EN AZURE COSMOS DB")
        print("="*80)

        # Conteo de registros por colección
        for c_name, cont in containers.items():
            query = "SELECT VALUE COUNT(1) FROM c"
            items = list(cont.query_items(query=query, enable_cross_partition_query=True))
            count = items[0] if items else 0
            print(f"[COUNT] Colección '{c_name}': {count} documentos almacenados.")

        # Consulta de comprobación de privacidad
        print("\n[*] Comprobando regla de privacidad en Azure Cosmos DB:")
        print("    Consulta: SELECT c.id, c.alias, c.consentimiento_datos, c.ubicacion FROM c WHERE c.consentimiento_datos = false")
        query_privacy = "SELECT c.id, c.alias, c.consentimiento_datos, c.ubicacion FROM c WHERE c.consentimiento_datos = false"
        no_consent_items = list(containers[CONTAINER_USUARIOS].query_items(
            query=query_privacy,
            enable_cross_partition_query=True
        ))
        
        # Verificar que ninguno tenga 'ubicacion'
        with_location = [item for item in no_consent_items if "ubicacion" in item and item["ubicacion"] is not None]
        print(f"    - Total usuarios con consentimiento_datos = false encontrados: {len(no_consent_items)}")
        print(f"    - Usuarios sin consentimiento que CONSERVAN ubicacion: {len(with_location)}")
        if len(with_location) == 0:
            print("    [RESULTADO AUDITORÍA: APROBADO] Ningún usuario sin consentimiento conserva datos geográficos.")
        else:
            print("    [ALERTA DE AUDITORÍA: FALLO] Se detectaron fugas de información geográfica.")

        print("\n" + "="*80)
        print(">> PROCESO ETL Y CARGA EN LA NUBE COMPLETADOS EXITOSAMENTE")
        print("="*80)


# ==============================================================================
# PUNTO DE ENTRADA
# ==============================================================================
if __name__ == "__main__":
    etl = Community360ETL()
    etl.read_raw_files()
    etl.process_data()
    etl.export_clean_files()
    etl.upload_to_cosmos()
