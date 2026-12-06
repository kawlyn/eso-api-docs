+++
title = "GetItemSetBonusInfo"
api_version = "101051"
category = "General"
+++

# GetItemSetBonusInfo

Retrieves information about a specific bonus slot for an item set, including the number of items required, the description, and whether it is a perfected bonus.

## Signature

```lua
GetItemSetBonusInfo(*integer* _itemSetId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |
| index | luaindex | The index of the bonus slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequired | integer | The number of items required to activate the bonus. |
| bonusDescription | string | The description text of the bonus. |
| isPerfectedBonus | bool | True if the bonus is a perfected bonus. |

## Example

```lua
local numRequired, bonusDescription, isPerfectedBonus = GetItemSetBonusInfo(12345, 1)
