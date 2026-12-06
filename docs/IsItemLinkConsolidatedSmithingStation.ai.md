+++
title = "IsItemLinkConsolidatedSmithingStation"
api_version = "101051"
category = "General"
+++

# IsItemLinkConsolidatedSmithingStation

Checks if a given item link represents a consolidated smithing station.

## Signature

```lua
IsItemLinkConsolidatedSmithingStation(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isConsolidatedSmithingStation | bool | True if the item link is a consolidated smithing station, false otherwise. |

## Example

```lua
if IsItemLinkConsolidatedSmithingStation(itemLink) then
    self:LayoutConsolidatedStationUnlockProgress(itemLink)
end
