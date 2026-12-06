+++
title = "GetQuestToolCooldownInfo"
api_version = "101051"
category = "General"
+++

# GetQuestToolCooldownInfo

Returns the remaining time and total duration of a quest tool's cooldown in milliseconds.

## Signature

```lua
GetQuestToolCooldownInfo(luaindex journalQuestIndex, luaindex toolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest in the journal. |
| toolIndex | luaindex | The index of the specific tool. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remain | integer | The remaining cooldown time in milliseconds. |
| duration | integer | The total cooldown duration in milliseconds. |

## Example

```lua
local remaining, duration = GetQuestToolCooldownInfo(inventorySlot.questIndex, inventorySlot.toolIndex)
UpdateCooldown(inventorySlot, remaining, duration)
