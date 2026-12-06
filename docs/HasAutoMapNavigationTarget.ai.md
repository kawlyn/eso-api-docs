+++
title = "HasAutoMapNavigationTarget"
api_version = "101051"
category = "General"
+++

# HasAutoMapNavigationTarget

Checks whether the current map has an active auto navigation target.

## Signature

```lua
HasAutoMapNavigationTarget()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAutoMapNavigationTarget | bool | `true` if an auto map navigation target exists, otherwise `false`. |

## Example

```lua
if HasAutoMapNavigationTarget() then
    local normalizedX, normalizedY = GetAutoMapNavigationNormalizedPositionForCurrentMap()
    g_mapPinManager:CreatePin(MAP_PIN_TYPE_AUTO_MAP_NAVIGATION_PING, "pings", normalizedX, normalizedY)
end
