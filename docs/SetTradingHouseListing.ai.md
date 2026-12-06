+++
title = "SetTradingHouseListing"
api_version = "101051"
category = "General"
+++

# SetTradingHouseListing

Sets the trading house listing data for the specified tooltip index.

## Signature

```lua
SetTradingHouseListing(*luaindex* _tradingHouseIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradingHouseIndex | luaindex | The index of the trading house listing slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tradingHouseListingIndex = ZO_Inventory_GetSlotIndex(inventorySlot)
ItemTooltip:SetTradingHouseListing(tradingHouseListingIndex)
