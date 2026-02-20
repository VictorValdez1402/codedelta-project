import mercadopago
from flask import current_app

def crear_preferencia():
    sdk = mercadopago.SDK(current_app.config['MP_ACCESS_TOKEN'])

    preference_data = {
        "items": [
            {
                "title": "Inicio de Proyecto CodeDelta",
                "quantity": 1,
                "currency_id": "MXN",
                "unit_price": 6000.00
            }
        ]
    }

    preference_response = sdk.preference().create(preference_data)
    return preference_response["response"]["init_point"]