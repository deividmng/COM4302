## Diagrama de flujo del programa

```mermaid
flowchart TD
    A[Inicio] --> B[Cargar registros desde tracker_records.json]
    B --> C[Mostrar mensaje de bienvenida]
    C --> D[Mostrar menú principal]

    D --> E[El usuario introduce una opción]
    E --> F{¿Qué opción ha seleccionado?}

    F -->|1. Añadir registro| G[Solicitar todos los datos]
    G --> H[Validar datos introducidos]
    H --> I{¿Existe el usuario con esta fecha?}
    I -->|Sí| J[Mostrar que el registro ya existe]
    I -->|No| K[Añadir registro a la lista]
    K --> L[Calcular puntuación y clasificación]
    J --> D
    L --> D

    F -->|2. Actualizar registro| M[Solicitar ID del usuario]
    M --> N{¿Existe el ID?}
    N -->|Sí| O[Solicitar los nuevos datos]
    O --> P[Actualizar el registro encontrado]
    P --> D
    N -->|No| Q[Mostrar que no existe el registro]
    Q --> D

    F -->|3. Mostrar resumen| R[Solicitar ID del usuario]
    R --> S{¿Tiene registros ese usuario?}
    S -->|Sí| T[Calcular totales, medias e impacto]
    T --> U[Mostrar resumen y clasificaciones]
    U --> D
    S -->|No| V[Mostrar que no existen registros]
    V --> D

    F -->|4. Mostrar alertas| W[Solicitar ID del usuario]
    W --> X{¿Tiene registros ese usuario?}
    X -->|Sí| Y[Comprobar pantalla, transporte, reciclaje y bienestar]
    Y --> Z[Mostrar alertas]
    Z --> D
    X -->|No| AA[Mostrar que no existen registros]
    AA --> D

    F -->|5. Consultar registros| AB[Solicitar ID del usuario]
    AB --> AC{¿Tiene registros ese usuario?}
    AC -->|Sí| AD[Mostrar todos sus registros]
    AD --> AE[Calcular puntuación y clasificación]
    AE --> D
    AC -->|No| AF[Mostrar que no existen registros]
    AF --> D

    F -->|6. Guardar y salir| AG[Guardar registros en JSON]
    AG --> AH[Mostrar mensaje de despedida]
    AH --> AI[Fin]

    F -->|Opción no válida| AJ[Mostrar mensaje de error]
    AJ --> D
```