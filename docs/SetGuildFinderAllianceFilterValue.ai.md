+++
title = "SetGuildFinderAllianceFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderAllianceFilterValue

Sets the filter value for a specific alliance in the Guild Finder.

## Signature

```lua
SetGuildFinderAllianceFilterValue([Alliance|#Alliance] alliance, bool hasAlliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | [Alliance|#Alliance] | The alliance to set the filter for. |
| hasAlliance | bool | Whether the alliance is selected in the filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local alliance = ALLIANCE_ALDTOR
local isSelected = true
SetGuildFinderAllianceFilterValue(alliance, isSelected)
