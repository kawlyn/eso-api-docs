+++
title = "CanUndoLastHousingEditorCommand"
api_version = "101051"
category = "General"
+++

# CanUndoLastHousingEditorCommand

Checks whether the last housing editor command can be undone.

## Signature

```lua
CanUndoLastHousingEditorCommand()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canUndo | bool | True if the last housing editor command can be undone, false otherwise. |

## Example

```lua
local canUndo = CanUndoLastHousingEditorCommand()
