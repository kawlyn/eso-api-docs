+++
title = "GetTradeItemBagAndSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetTradeItemBagAndSlot

Retrieves the bag ID and slot index for an item in a specific trade slot.

## Signature

```lua
GetTradeItemBagAndSlot(*[TradeParticipant|#TradeParticipant]* _who_, *luaindex* _tradeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| who | [TradeParticipant|#TradeParticipant] | The trade participant to query (e.g., `TRADE_ME`). |
| tradeIndex | luaindex | The index of the trade slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag]:nilable | The bag ID of the item, or nil if the slot is empty. |
| slotIndex | integer:nilable | The slot index of the item, or nil if the slot is empty. |

## Example

```lua
local tradeIndex = 1
local bagId, slotIndex = GetTradeItemBagAndSlot(TRADE_ME, tradeIndex)
if bagId and slotIndex then
    print("Item found in bag " .. bagId .. " slot " .. slotIndex)
end
