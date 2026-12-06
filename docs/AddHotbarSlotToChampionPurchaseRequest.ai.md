+++
title = "AddHotbarSlotToChampionPurchaseRequest"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# AddHotbarSlotToChampionPurchaseRequest

Adds a hotbar slot to the request for purchasing a champion skill.

## Signature

```lua
AddHotbarSlotToChampionPurchaseRequest(luaindex slotIndex, integer championSkillId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The index of the hotbar slot. |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local slotIndex = 1
local championSkillId = 12345
AddHotbarSlotToChampionPurchaseRequest(slotIndex, championSkillId)
