+++
title = "GetItemLinkContainerSetBonusInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkContainerSetBonusInfo

Retrieves information about a specific set bonus on an item link, including the number of items required, the bonus description, and whether the bonus is a perfected version.

## Signature

```lua
GetItemLinkContainerSetBonusInfo(string itemLink, luaindex containerSetIndex, luaindex bonusIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |
| containerSetIndex | luaindex | The index of the container set. |
| bonusIndex | luaindex | The index of the specific bonus to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequired | integer | The number of items required to activate the bonus. |
| bonusDescription | string | The description of the set bonus. |
| isPerfectedBonus | bool | True if the bonus is a perfected version. |

## Example

```lua
local itemLink = "..."
local setIndex = 1
local bonusIndex = 1
local numRequired, bonusDescription, isPerfectedBonus = GetItemLinkContainerSetBonusInfo(itemLink, setIndex, bonusIndex)
