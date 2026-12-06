+++
title = "GenerateQuestEndingTooltipLine"
api_version = "101051"
category = "General"
+++

# GenerateQuestEndingTooltipLine

Generates tooltip text and color information for the ending of a quest.

## Signature

```lua
GenerateQuestEndingTooltipLine(luaindex questIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The generated tooltip text. |
| interfaceColorType | [InterfaceColorType|#InterfaceColorType] | The interface color type for the text. |
| color | integer | The color integer for the text. |

## Example

```lua
local text = GenerateQuestEndingTooltipLine(questIndex)
