+++
title = "AppendDigSiteAntiquities"
api_version = "101051"
category = "General"
+++

# AppendDigSiteAntiquities

Adds antiquity information to a tooltip based on the provided dig site ID.

## Signature

```lua
AppendDigSiteAntiquities(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The ID of the dig site to display antiquities for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local digSiteId = 12345
ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION):AppendDigSiteAntiquities(digSiteId)
