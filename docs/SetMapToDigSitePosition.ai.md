+++
title = "SetMapToDigSitePosition"
api_version = "101051"
category = "General"
+++

# SetMapToDigSitePosition

Sets the world map view to the location of a specific dig site and returns the result of the operation.

## Signature

```lua
SetMapToDigSitePosition(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The ID of the dig site to set the map to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | The result of the map change operation. |

## Example

```lua
local result = SetMapToDigSitePosition(12345)
if result == SET_MAP_RESULT_MAP_CHANGED then
    -- Map was successfully updated
end
