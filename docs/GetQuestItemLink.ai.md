+++
title = "GetQuestItemLink"
api_version = "101051"
category = "General"
+++

# GetQuestItemLink

Returns the item link for a specific quest item slot based on the provided quest, step, and condition indices.

## Signature

```lua
GetQuestItemLink(*luaindex* _aQuestIndex_, *luaindex* _aStepIndex_, *luaindex* _aConditionIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aQuestIndex | luaindex | The index of the quest. |
| aStepIndex | luaindex | The index of the quest step. |
| aConditionIndex | luaindex | The index of the quest condition. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local link = GetQuestItemLink(questIndex, stepIndex, conditionIndex, LINK_STYLE_SHORT)
