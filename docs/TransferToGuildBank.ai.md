+++
title = "TransferToGuildBank"
api_version = "101051"
category = "Guilds"
+++

# TransferToGuildBank

Transfers an item from a specific bag and slot to the guild bank.

## Signature

```lua
TransferToGuildBank(*[Bag|#Bag]* _sourceBagId_, *integer* _sourceSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceBagId | [Bag|#Bag] | The ID of the bag containing the item to transfer. |
| sourceSlotIndex | integer | The index of the slot within the bag to transfer. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TransferToGuildBank(sourceBag, sourceSlot)
