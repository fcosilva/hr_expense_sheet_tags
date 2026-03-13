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

## Traducciones

Incluye archivos `.po` para:

- `es`
- `es_EC`

## Licencia

LGPL-3. Ver archivo [LICENSE](./LICENSE).

## Autor

OpenLab
