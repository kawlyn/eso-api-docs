+++
title = "GetItemLinkStacks"
api_version = "101051"
category = "General"
+++

# GetItemLinkStacks

Returns the number of stacks for the specified item link in various inventory locations.

## Signature

```lua
GetItemLinkStacks(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for stack counts. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stackCountBackpack | integer | The number of stacks in the backpack. |
| stackCountBank | integer | The number of stacks in the bank. |
| stackCountCraftBag | integer | The number of stacks in the craft bag. |
| stackCountHouseBanks | integer | The number of stacks in house banks. |
| stackCountFurnitureVault | integer | The number of stacks in the furniture vault. |
| stackCountVengeanceBag | integer | The number of stacks in the vengeance bag. |

## Example

```lua
local bagCount, bankCount, craftBagCount, houseBanksCount, furnitureVaultCount, vengeanceBagCount = GetItemLinkStacks(itemLink)
