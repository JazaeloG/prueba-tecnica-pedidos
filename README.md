# API GESTION DE PEDIDOS

La API cuenta con servicios expuestos para poder gestionar pedidos.

---

## Requisitos Previos

- **Python** 3.13 o superior  
- Instalacion de las dependencias del proyecto [Instalación dependencias](#instalacióndependencias)

---

### Operaciones disponibles:
- Crear pedidos con productos.
- Consultar los pedidos todos los pedidos (con paginado).
- Consultar un pedido en especifico
- Eliminar pedido en especifico.

---

## INDICE
1. [Clonar repositorio](#clonacion-repositorio)
2. [Instalación dependencias](#instalacióndependencias)
3. [Ejecutar el Servidor](#ejecutar-servidor)
4. [Endpoints](#endpoints)
   - [Pedidos](#pedidos)
   - [Reportes](#reportes)
5. [Ejemplos de peticion y respuestas](#ejemplos-de-peticiones-respuestas)

## Clonacion del repositorio

1. Primero debes clonar el repositorio con el siguiente comando:
```bash
git clone https://github.com/JazaeloG/prueba-tecnica-pedidos.git
```

2. Accede a la carpeta clonada y crea un entorno virtual:
    ```bash
   cd ./prueba-tecnica-pedidos
   ```

   ```bash
   python -m venv venv
   ```

   Activar el entorno:
   - **Linux/Mac**: `source venv/bin/activate`
   - **Windows**: `venv\Scripts\activate`


## Instalacion de dependencias
Para ejecutar el proyecto es necesario tener ciertas dependencias en el entorno virtual instaladas para su funcionamiento las cuales instalaremos una vez activado el entorno con el comando:


```bash
pip install -r requirements.txt
```

## ▶️ Ejecutar el servidor

Para iniciar la API en modo de desarrollo:

```bash
uvicorn app.main:app --reload
```

Una vez levantado, el servidor estará disponible en:

* 📑 **Documentación Swagger (interactiva):**
  👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

* 📘 **Documentación alternativa (ReDoc):**
  👉 [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 📂 Endpoints

### 🔹 Pedidos (`/orders`)

| Acción                    | Método | URL                  | Descripción                                                               |
| ------------------------- | ------ | -------------------- | ------------------------------------------------------------------------- |
| Crear un pedido           | POST   | `/orders/`           | Crea un nuevo pedido con al menos un producto. Devuelve el ID del pedido. |
| Listar todos los pedidos  | GET    | `/orders/`           | Obtiene todos los pedidos registrados (incluye paginación).               |
| Obtener un pedido por ID  | GET    | `/orders/{order_id}` | Retorna los detalles de un pedido específico por su ID.                   |
| Eliminar un pedido por ID | DELETE | `/orders/{order_id}` | Elimina un pedido específico. Devuelve confirmación de borrado.           |

---

### 🔹 Reportes (`/reports`)

| Acción                 | Método | URL                     | Descripción                                           |
| ---------------------- | ------ | ----------------------- | ----------------------------------------------------- |
| Total de ventas        | GET    | `/reports/sales`        | Calcula el monto total de ventas de todos los pedidos |
| Productos más vendidos | GET    | `/reports/top-products` | Obtiene un ranking con los 3 productos más vendidos   |

---

## 🧪 Ejemplos de uso

### Crear un pedido

```http
POST /orders/
```

```json
{
  "customer_name": "Jazael Galindo",
  "items": [
    {
      "name": "Skin de Lolcito",
      "price": 1000
    },
    {
      "name": "Skin de Fortnite",
      "price": 800
    }
  ]
}
```

**Respuesta:**

```json
{
  "success": true,
  "message": "Order created successfully",
  "data": {
    "id": 6,
    "customer_name": "Jazael Galindo",
    "created_at": "2025-08-25T13:59:24.983755",
    "items": [
      {
        "id": 13,
        "name": "Skin de Lolcito",
        "price": 1000
      }
    ],
    "total_amount": 1000
  }
}
```

### Listar pedidos
Querys de paginado opcionales por defecto page=1, size=100
```http
GET /orders?page=1&size=10
```

**Respuesta:**

```json
{
  "success": true,
  "message": "Orders retrieved successfully",
  "data": {
    "data": [
      /* Pedidos */
    ],
    "total": 1,
    "page": 1,
    "size": 10,
    "total_pages": 1,
    "has_next": false,
    "has_prev": false
  }
}
```

### Total de ventas
```http
GET /reports/sales
```

**Respuesta:**

```json
{
  "number_of_orders": 5,
  "total_sales": 2182.94
}
```

### Top 3 productos más vendidos
```http
GET /reports/top-products
```

**Respuesta:**

```json
{
  "top_products": [
    {
      "product_name": "Pay Limon",
      "sales_count": 5,
      "total_revenue": 106.96
    },
    {
      "product_name": "Skin de Lolcito",
      "sales_count": 2,
      "total_revenue": 2000
    },
    {
      "product_name": "Peperonni",
      "sales_count": 2,
      "total_revenue": 40
    }
  ]
}
```


## Importacion peticiones en Postman
Puedes importar las peticiones predefinidas en Postman usando el archivo requests.htpp que se encuentra en la raiz del proyecto.
