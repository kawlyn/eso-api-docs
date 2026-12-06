+++
title = "AppendSkyshardHint"
api_version = "101051"
category = "General"
+++

# AppendSkyshardHint

Adds a hint line to a map tooltip for a specific skyshard.

## Signature

```lua
function AppendSkyshardHint(skyshardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard to display a hint for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION)
tooltip:AppendSkyshardHint(pin:GetSkyshardId())
