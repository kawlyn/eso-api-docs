+++
title = "SetGuiHidden"
api_version = "101051"
category = "General"
+++

# SetGuiHidden

Toggles the visibility of a specified GUI element.

## Signature

```lua
SetGuiHidden(string guiName, bool hidden)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guiName | string | The name of the GUI element to toggle. |
| hidden | bool | `true` to hide the GUI element, `false` to show it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuiHidden("app", true)
