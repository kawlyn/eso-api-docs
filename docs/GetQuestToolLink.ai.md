+++
title = "GetQuestToolLink"
api_version = "101051"
category = "General"
+++

# GetQuestToolLink

Returns the link string for a specific quest tool based on the provided quest index, tool index, and link style.

## Signature

```lua
GetQuestToolLink(luaindex aQuestIndex, luaindex aToolIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aQuestIndex | luaindex | The index of the quest. |
| aToolIndex | luaindex | The index of the tool. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The link string for the quest tool. |

## Example

```lua
local link = GetQuestToolLink(1, 0, LINK_STYLE_SHORT)
