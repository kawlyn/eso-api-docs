+++
title = "GetCurrentHousingEditorHistoryCommandIndex"
api_version = "101051"
category = "General"
+++

# GetCurrentHousingEditorHistoryCommandIndex

Returns the current index of the housing editor history command stack.

## Signature

```lua
GetCurrentHousingEditorHistoryCommandIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | integer | The current index of the housing editor history command stack. |

## Example

```lua
local currentCommandIndex = GetCurrentHousingEditorHistoryCommandIndex()
