# HR Expense Sheet Tags (Odoo 17)

Módulo para clasificar gastos (`hr.expense`) e informes de gastos (`hr.expense.sheet`) mediante etiquetas.

## Objetivo

Agregar una capa simple de clasificación para gastos y reportes de gastos sin alterar el flujo estándar de aprobación/contabilización de `hr_expense`.

## Funcionalidades

- Nuevo modelo `hr.expense.sheet.tag` para administrar etiquetas.
- Campo `tag_ids` en `hr.expense` y `hr.expense.sheet`.
- Etiquetas visibles en formularios de gasto y reporte de gastos.
- Columna de etiquetas en vistas lista (opcional).
- Búsqueda por etiquetas, filtro de registros etiquetados y agrupación por etiquetas.
- Menú de configuración para mantener etiquetas:
  - `Gastos > Configuración > Etiquetas de informes de gastos`
- Personalización del PDF `Reporte de gastos`:
  - Cabecera con `Fecha reporte` y `Estado`.
  - Detalle con columna `Categoría`, etiqueta `Descripción` y `Distribución analítica` (cuenta + porcentaje).
  - Se elimina `Precio unitario` y `Cantidad` para optimizar espacio en contextos donde la cantidad es siempre 1.
  - El reporte prioriza `Impuesto` (monto) y `Total` por línea.
- Anexos PDF mejorados para auditoría:
  - Separador entre el reporte principal y los anexos.
  - Se anexan sustentos de líneas (`hr.expense`).
  - Se anexan también adjuntos de cabecera del reporte (`hr.expense.sheet`) sin duplicar archivos por `checksum`.
  - Separador específico para distinguir anexos de cabecera del reporte.

## Dependencias

- `hr_expense`

## Seguridad

- Usuarios de gastos (`hr_expense.group_hr_expense_user`): lectura de etiquetas.
- Managers de gastos (`hr_expense.group_hr_expense_manager`): crear/editar/eliminar etiquetas.
- Regla multi-compañía para restringir visualización por `company_id`.

## Instalación / actualización

```bash
docker-compose run --rm web-dev odoo -d openlab-dev -u hr_expense_sheet_tags --stop-after-init
docker-compose restart web-dev
```

## Comportamiento de anexos en impresión

- Orden del PDF final:
  1. Reporte de gastos.
  2. Separador `Anexos del Reporte`.
  3. Sustentos de líneas de gasto.
  4. (Si aplica) Separador `Anexos de Cabecera del Reporte`.
  5. Adjuntos cargados en `hr.expense.sheet` no presentes en líneas.
- Recomendación de uso:
  - Para reportes `OTROS`, adjuntar en `hr.expense.sheet` la factura global del colaborador emitida a nombre de la organización.

## Traducciones

Incluye archivos `.po` para:

- `es`
- `es_EC`

## Licencia

LGPL-3. Ver archivo [LICENSE](./LICENSE).

## Autor

OpenLab
