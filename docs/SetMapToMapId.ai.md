+++
title = "SetMapToMapId"
api_version = "101051"
category = "General"
+++

# SetMapToMapId

Sets the player's current map to the specified map ID and returns a result code indicating the outcome of the operation.

## Signature

```lua
SetMapToMapId(*integer* _mapId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mapId | integer | The unique identifier of the map to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | A code indicating the result of the map change attempt. |

## Example

```lua
if SetMapToMapId(12345) == SET_MAP_RESULT_MAP_CHANGED then
    -- Map successfully changed
end
