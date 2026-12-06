+++
title = "SetQuestItem"
api_version = "101051"
category = "General"
+++

# SetQuestItem

Sets quest item information on a tooltip using the provided quest, step, and condition indices.

## Signature

```lua
SetQuestItem(luaindex questIndex, luaindex stepIndex, luaindex conditionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | None |
| stepIndex | luaindex | None |
| conditionIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetQuestItem(inventorySlot.questIndex, inventorySlot.stepIndex, inventorySlot.conditionIndex)
