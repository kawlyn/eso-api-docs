+++
title = "AppendZoneSpectacleTooltip"
api_version = "101051"
category = "General"
+++

# AppendZoneSpectacleTooltip

Appends a section to the specified tooltip containing information about a zone spectacle event.

## Signature

```lua
AppendZoneSpectacleTooltip(spectacleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| spectacleId | integer | The ID of the spectacle event to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local informationTooltip = ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION)
informationTooltip:AppendZoneSpectacleTooltip(spectacleId)
