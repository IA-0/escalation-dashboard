"""
Inserta 8 conversaciones de ejemplo realistas en la base de datos.
Ejecutar: python seed_data.py
"""
import sqlite3
from app.database import DB_PATH, init_db

SEED = [
    {
        "contact_number": "+59899123456",
        "contact_name": "Valentina Rodríguez",
        "last_message": "Esto es un ESCÁNDALO, llevo tres días esperando mi pedido y nadie me da una respuesta. Quiero hablar con una persona YA.",
        "escalation_reason": "cliente enojado",
        "status": "pending",
        "created_at": "2026-07-22 08:14:03",
    },
    {
        "contact_number": "+59898765432",
        "contact_name": "Martín Fernández",
        "last_message": "Necesito integrar el sistema con nuestro ERP SAP, ¿tienen soporte para webhooks personalizados con autenticación OAuth2?",
        "escalation_reason": "consulta técnica compleja",
        "status": "pending",
        "created_at": "2026-07-22 09:02:47",
    },
    {
        "contact_number": "+59891234567",
        "contact_name": "Lucía Bentancur",
        "last_message": "Quiero que me devuelvan el dinero. El producto llegó roto y el seguro de envío debería cubrir esto.",
        "escalation_reason": "pedido de reembolso",
        "status": "resolved",
        "created_at": "2026-07-21 14:30:00",
        "resolved_at": "2026-07-21 16:45:22",
    },
    {
        "contact_number": "+59892345678",
        "contact_name": "Diego Suárez",
        "last_message": "¿Ustedes hacen envíos a Rivera? Porque la página dice 'todo el país' pero el bot me dice que no está disponible.",
        "escalation_reason": "pregunta fuera de alcance del bot",
        "status": "pending",
        "created_at": "2026-07-22 10:55:19",
    },
    {
        "contact_number": "+59893456789",
        "contact_name": "Sofía Pérez",
        "last_message": "Hola, ¿cómo están? Quería preguntar si tienen planes corporativos para empresas de más de 50 empleados con factura a nombre de empresa.",
        "escalation_reason": "pregunta fuera de alcance del bot",
        "status": "pending",
        "created_at": "2026-07-22 11:20:44",
    },
    {
        "contact_number": "+59894567890",
        "contact_name": "Andrés Cabrera",
        "last_message": "Me cobraron DOS veces en la tarjeta. Tengo el comprobante. Si no me solucionan esto hoy voy a hacer una denuncia en URSEC.",
        "escalation_reason": "cliente enojado",
        "status": "pending",
        "created_at": "2026-07-22 12:08:31",
    },
    {
        "contact_number": "+59895678901",
        "contact_name": "Camila Hernández",
        "last_message": "Necesito la API key para el entorno de producción. El bot me mandó a documentación pero el link está roto y el equipo dev necesita esto urgente.",
        "escalation_reason": "consulta técnica compleja",
        "status": "resolved",
        "created_at": "2026-07-21 09:00:00",
        "resolved_at": "2026-07-21 10:12:05",
    },
    {
        "contact_number": "+59896789012",
        "contact_name": "Federico González",
        "last_message": "Compré el plan anual hace 8 días y quiero cancelar y que me devuelvan la parte proporcional. ¿Cuál es el proceso?",
        "escalation_reason": "pedido de reembolso",
        "status": "pending",
        "created_at": "2026-07-22 13:45:00",
    },
]


def seed():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    existing = conn.execute("SELECT COUNT(*) FROM escalations").fetchone()[0]
    if existing > 0:
        print(f"La base ya tiene {existing} registros. Limpiando y re-seeding...")
        conn.execute("DELETE FROM escalations")

    for item in SEED:
        cols = ", ".join(item.keys())
        placeholders = ", ".join("?" for _ in item)
        conn.execute(
            f"INSERT INTO escalations ({cols}) VALUES ({placeholders})",
            list(item.values()),
        )

    conn.commit()
    conn.close()
    print(f"OK: {len(SEED)} escalaciones insertadas en {DB_PATH}")


if __name__ == "__main__":
    seed()
