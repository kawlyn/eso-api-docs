+++
title = "GetNamedSibling"
api_version = "101051"
category = "General"
+++

# GetNamedSibling

Retrieves a child control with the specified name from the control's parent container.

## Signature

```lua
GetNamedSibling(string siblingName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| siblingName | string | The name of the sibling control to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| returnedControl | object | The control with the specified name, or nil if not found. |

## Example

```lua
local dropdown = ZO_ComboBox_ObjectFromContainer(control:GetNamedSibling("ComboBox"))
