+++
title = "AppendQuestCondition"
api_version = "101051"
category = "General"
+++

# AppendQuestCondition

Appends quest condition text to a tooltip control.

## Signature

```lua
AppendQuestCondition(*luaindex* _questIndex_, *luaindex* _stepIndex_, *luaindex* _conditionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the quest. |
| stepIndex | luaindex | The index of the quest step. |
| conditionIndex | luaindex | The index of the quest condition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION)
tooltip:AppendQuestCondition(questIndex, stepIndex, conditionIndex)
