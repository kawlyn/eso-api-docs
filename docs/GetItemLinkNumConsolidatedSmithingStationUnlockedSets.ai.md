+++
title = "GetItemLinkNumConsolidatedSmithingStationUnlockedSets"
api_version = "101051"
category = "General"
+++

# GetItemLinkNumConsolidatedSmithingStationUnlockedSets

Returns the number of unlocked sets for a smithing station from the provided item link.

## Signature

```lua
*GetItemLinkNumConsolidatedSmithingStationUnlockedSets(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for unlocked smithing station sets. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnlockedSets | integer | The number of unlocked sets for the smithing station. |

## Example

```lua
local numUnlockedSets = GetItemLinkNumConsolidatedSmithingStationUnlockedSets(itemLink)
