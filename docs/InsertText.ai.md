+++
title = "InsertText"
api_version = "101051"
category = "General"
+++

# InsertText

Inserts the specified text into the control.

## Signature

```lua
InsertText(*string* _text_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text to insert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local textToInsert = "Test message"
self.editControl:InsertText(textToInsert)
