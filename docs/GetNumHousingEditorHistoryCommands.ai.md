+++
title = "GetNumHousingEditorHistoryCommands"
api_version = "101051"
category = "General"
+++

# GetNumHousingEditorHistoryCommands

Returns the number of commands in the housing editor history stack.

## Signature

```lua
GetNumHousingEditorHistoryCommands()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCommands | integer | The number of commands in the history stack. |

## Example

```lua
local numCommands = GetNumHousingEditorHistoryCommands()
