LLAMA_CLI_PATH = ".\\llama\\llama-cli.exe"
MODEL_PATH = ".\\models\\gemma-2-2b-it-Q4_K_M.gguf"
GRAMMAR_PATH = ".\\grammar.gbnf"
MAX_TOKENS = "120"
TIMEOUT_SECONDS = 120


ALLOWED_ACTIONS = {
    ("usuario", "crear"): {
        "method": "POST",
        "endpoint": "/usuario/crear",
        "required": ["nombre", "email", "password"],
    },
    ("usuario", "actualizar"): {
        "method": "PUT",
        "endpoint": "/usuario/actualizar",
        "required": ["id"],
    },
    ("usuario", "obtener"): {
        "method": "GET",
        "endpoint": "/usuario/obtener/{id}",
        "required": ["id"],
    },
    ("usuario", "listar"): {
        "method": "GET",
        "endpoint": "/usuario/listar",
        "required": [],
    },
    ("inventario", "crear_producto"): {
        "method": "POST",
        "endpoint": "/inventario/crear",
        "required": ["nombre", "descripcion"],
    },
    ("inventario", "actualizar_producto"): {
        "method": "PUT",
        "endpoint": "/inventario/actualizar",
        "required": ["id"],
    },
    ("inventario", "aumentar_stock"): {
        "method": "PUT",
        "endpoint": "/inventario/aumentar_stock",
        "required": ["id", "cantidad"],
    },
    ("inventario", "disminuir_stock"): {
        "method": "PUT",
        "endpoint": "/inventario/disminuir_stock",
        "required": ["producto_id", "cantidad"],
    },
    ("venta", "crear"): {
        "method": "POST",
        "endpoint": "/venta/crear",
        "required": ["usuario_id", "det_venta"],
    },
    ("venta", "crear_detalle"): {
        "method": "POST",
        "endpoint": "/detalle_venta/crear",
        "required": ["venta_id", "producto_id", "precio_unitario", "cantidad"],
    },
    ("venta", "anular"): {
        "method": "PUT",
        "endpoint": "/venta/anular",
        "required": ["usuario_id"],
    },
    ("compra", "crear"): {
        "method": "POST",
        "endpoint": "/compra/crear",
        "required": ["usuario_id", "det_compra"],
    },
    ("compra", "crear_detalle"): {
        "method": "POST",
        "endpoint": "/detalle_compra/crear",
        "required": ["compra_id", "producto_id", "precio_unitario"],
    },
    ("compra", "anular"): {
        "method": "PUT",
        "endpoint": "/compra/anular",
        "required": ["usuario_id"],
    },
}
