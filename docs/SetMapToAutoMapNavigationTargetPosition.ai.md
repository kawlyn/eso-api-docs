+++
title = "SetMapToAutoMapNavigationTargetPosition"
api_version = "101051"
category = "General"
+++

# SetMapToAutoMapNavigationTargetPosition

Attempts to set the world map to the position defined by auto navigation and returns a result code indicating whether the map actually changed.

## Signature

```lua
SetMapToAutoMapNavigationTargetPosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | SetMapResultCode | Result code indicating whether the map changed. |

## Example

```lua
local setMapResult = SetMapToAutoMapNavigationTargetPosition()
if setMapResult == SET_MAP_RESULT_MAP_CHANGED then
    self:HandleAutoNavigationMapChange(currentFrameTimeS)
else
    -- No further to go
end
