+++
title = "GetTextForLines"
api_version = "101051"
category = "General"
+++

# GetTextForLines

Retrieves the text content from a control body between the specified start and end line indices.

## Signature

```lua
GetTextForLines(luaindex startLine, luaindex endLine)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startLine | luaindex | The starting line index. |
| endLine | luaindex | The ending line index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text content between the specified lines. |

## Example

```lua
local text = control.body:GetTextForLines(1, 5)
