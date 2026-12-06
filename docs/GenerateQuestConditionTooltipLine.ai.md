+++
title = "GenerateQuestConditionTooltipLine"
api_version = "101051"
category = "General"
+++

# GenerateQuestConditionTooltipLine

Generates a tooltip line string for a specific quest condition.

## Signature

```lua
GenerateQuestConditionTooltipLine(luaindex questIndex, luaindex stepIndex, luaindex conditionIndex, bool useShortDescription)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | None |
| stepIndex | luaindex | None |
| conditionIndex | luaindex | None |
| useShortDescription | bool | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The generated tooltip string. |
| interfaceColorType | [InterfaceColorType|#InterfaceColorType] | The color type for the text. |
| color | integer | The specific color integer. |

## Example

```lua
local text = GenerateQuestConditionTooltipLine(questIndex, stepIndex, conditionIndex)
