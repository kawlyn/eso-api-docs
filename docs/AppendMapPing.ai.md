+++
title = "AppendMapPing"
api_version = "101051"
category = "General"
+++

# AppendMapPing

Appends a map ping to the tooltip.

## Signature

```lua
AppendMapPing(integer pingType, string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pingType | integer | The type of ping to append. |
| unitTag | string | The unit tag associated with the ping. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION):AppendMapPing(MAP_PIN_TYPE_PING, pin:GetUnitTag())
