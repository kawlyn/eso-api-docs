+++
title = "GetLootTributeCardUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetLootTributeCardUpgradeInfo

Returns the patron definition ID and card index for a Tribute Card Upgrade loot item.

## Signature

```lua
GetLootTributeCardUpgradeInfo(*integer* _lootId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The ID of the loot item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tributePatronDefId | integer | The definition ID of the patron associated with the upgrade. |
| tributeCardIndex | luaindex | The index of the card in the patron's dock. |

## Example

```lua
local patronDefId, cardIndex = GetLootTributeCardUpgradeInfo(selectedData.lootId)
