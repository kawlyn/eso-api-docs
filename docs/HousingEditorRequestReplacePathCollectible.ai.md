+++
title = "HousingEditorRequestReplacePathCollectible"
api_version = "101051"
category = "Collectibles"
+++

# HousingEditorRequestReplacePathCollectible

Requests to replace the path collectible for a specific piece of furniture and returns the result of the request.

## Signature

```lua
HousingEditorRequestReplacePathCollectible(id64 furnitureId, integer collectiblieId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item to modify. |
| collectiblieId | integer | The ID of the collectible to replace the path with. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

```lua
local result = HousingEditorRequestReplacePathCollectible(furnitureId, collectibleId)
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
