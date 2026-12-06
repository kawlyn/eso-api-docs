+++
title = "CanUseQuestTool"
api_version = "101051"
category = "General"
+++

# CanUseQuestTool

Determines if a quest tool can be used based on the provided quest index and tool index.

## Signature

```lua
CanUseQuestTool(luaindex journalQuestIndex, luaindex toolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| journalQuestIndex | luaindex | The index of the quest associated with the tool. |
| toolIndex | luaindex | The index of the specific tool. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canUse | bool | True if the tool can be used, false otherwise. |

## Example

```lua
local canUse = CanUseQuestTool(inventorySlot.questIndex, inventorySlot.toolIndex)
