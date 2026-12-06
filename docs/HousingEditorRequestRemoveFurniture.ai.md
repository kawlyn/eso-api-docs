+++
title = "HousingEditorRequestRemoveFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestRemoveFurniture

Requests the removal of a specific piece of furniture from the player's housing inventory and returns the result of the request.

## Signature

```lua
HousingEditorRequestRemoveFurniture(*id64* _furnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture to be removed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | A value indicating the outcome of the removal request. |

## Example

```lua
local result = HousingEditorRequestRemoveFurniture(data.retrievableFurnitureId)
