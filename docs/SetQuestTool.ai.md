+++
title = "SetQuestTool"
api_version = "101051"
category = "General"
+++

# SetQuestTool

Sets the quest tool information on a tooltip.

## Signature

```lua
SetQuestTool(luaindex questIndex, luaindex toolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the quest. |
| toolIndex | luaindex | The index of the tool. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetQuestTool(questIndex, toolIndex)
