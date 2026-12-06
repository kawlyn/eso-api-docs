+++
title = "CanRedoLastHousingEditorCommand"
api_version = "101051"
category = "General"
+++

# CanRedoLastHousingEditorCommand

Checks if the last housing editor action can be redone.

## Signature

```lua
CanRedoLastHousingEditorCommand()
```

## Parameters

None

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canRedo | bool | True if the last housing editor action can be redone, otherwise false. |

## Example

```lua
local canRedo = CanRedoLastHousingEditorCommand()
