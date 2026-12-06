+++
title = "GetItemLinkSetBonusInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkSetBonusInfo

Retrieves information about a specific set bonus for an item link, including the number of items required, the bonus description, and whether the bonus is a perfected version.

## Signature

```lua
GetItemLinkSetBonusInfo(string itemLink, bool equipped, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |
| equipped | bool | Whether the item is equipped. |
| index | luaindex | The index of the set bonus to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequired | integer | The number of items required to activate the bonus. |
| bonusDescription | string | The description of the set bonus. |
| isPerfectedBonus | bool | Whether the bonus is a perfected version. |

## Example

```lua
local numRequired, bonusDescription, isPerfectedBonus = GetItemLinkSetBonusInfo(itemLink, equipped, bonusIndex)
if numRequired > 0 then
    print(bonusDescription)
end
