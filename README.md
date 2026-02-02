# Vecros Backend Assignment 

## Overview
This project implements a serverless backend system for managing drone-based warehouse inspections using AWS services.  
It supports creating inspections, listing inspections by warehouse and drone, and storing inspection-related data in DynamoDB.

The solution is built using AWS serverless architecture, ensuring scalability, high availability, and minimal operational overhead.

---

## Tech Stack
- AWS API Gateway (HTTP API)
- AWS Lambda (Python)
- Amazon DynamoDB
- Amazon S3
- AWS IAM
- Postman (API testing)
- Eraser.io (architecture diagram)

---

## Architecture
The backend follows a fully serverless architecture:

Client → API Gateway → Lambda → DynamoDB / S3

### Architecture Diagram
![Architecture Diagram](architecture/architecture.png)

---

## API Endpoints

### Create Inspection
**POST**
```

/warehouses/{warehouseId}/inspections

````

**Request Body**
```json
{
  "warehouseId": "W1",
  "droneId": "D2"
}
````

**Response**

```json
{
  "inspectionId": "uuid",
  "warehouseId": "W1",
  "droneId": "D2",
  "createdAt": "timestamp"
}
```

---

### List Inspections by Warehouse

**GET**

```
/warehouses/{warehouseId}/inspections
```

---

### List Inspections by Drone

**GET**

```
/drones/{droneId}/inspections
```

---

## DynamoDB Design

A single-table design is used for scalability and performance.

**Keys used:**

* Partition Key (PK): `WAREHOUSE#{warehouseId}`
* Sort Key (SK): `INSPECTION#{inspectionId}`

This design enables efficient querying of inspections by warehouse and drone.

### DynamoDB Screenshots

![DynamoDB Table Schema](ss/dynamodb-table-schema.png)
![Inserted Item](ss/dynamodb-item-inserted.png)

---

## Testing

All APIs were tested using Postman.

### Postman Screenshots

![Create Inspection](ss/postman-create-inspection.png)
![Get Inspections by Warehouse](ss/postman-get-warehouse.png)

---

## Project Structure

```
Vecros-Backend-Assignment/
├── lambda/
│   ├── createInspection.py
│   ├── listInspectionsByWarehouse.py
│   └── listInspectionsByDrone.py
├── architecture/
│   └── architecture.png
├── ss/
│   ├── postman-create-inspection.png
│   ├── postman-get-warehouse.png
│   ├── dynamodb-table-schema.png
│   └── dynamodb-item-inserted.png
└── README.md


