+++
title = "GetLastCraftingResultItemInfo"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultItemInfo

Retrieves information about an item from the last crafting result.

## Signature

```lua
GetLastCraftingResultItemInfo(*luaindex* _resultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resultIndex | luaindex | Index of the crafting result item to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the item. |
| icon | textureName | The icon of the item. |
| stack | integer | The stack size of the item. |
| sellPrice | integer | The sell price of the item. |
| meetsUsageRequirement | bool | Whether the item meets usage requirements. |
| equipType | [EquipType|#EquipType] | The equip type of the item. |
| itemType | [ItemType|#ItemType] | The type of the item. |
| itemStyleId | integer | The style ID of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the item. |
| soundCategory | [ItemUISoundCategory|#ItemUISoundCategory] | The sound category of the item. |
| itemInstanceId | integer | The instance ID of the item. |

## Example

```lua
local numItemsGained = 5
for i = 1, numItemsGained do
    local name, icon, stack, sellPrice, meetsUsageRequirement, equipType, itemType = GetLastCraftingResultItemInfo(i)
end
