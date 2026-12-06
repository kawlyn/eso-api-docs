+++
title = "HousingEditorSelectFurnitureById"
api_version = "101051"
category = "General"
+++

# HousingEditorSelectFurnitureById

Selects a specific piece of furniture in the housing editor using its ID and returns the result of the request.

## Signature

```lua
HousingEditorSelectFurnitureById(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture to select. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the furniture selection request. |

## Example

```lua
local result = HousingEditorSelectFurnitureById(1234567890)
