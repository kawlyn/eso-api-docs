+++
title = "AddControl"
api_version = "101051"
category = "General"
+++

# AddControl

Adds a control to a specific cell within a container, optionally using the last row.

## Signature

```lua
AddControl(control, cell, useLastRow)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The control to add. |
| cell | integer | The cell index. |
| useLastRow | bool | Whether to use the last row. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltipControl = ...
local moneyLine = ...
tooltipControl:AddControl(moneyLine)
