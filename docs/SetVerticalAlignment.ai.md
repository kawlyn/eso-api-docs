+++
title = "SetVerticalAlignment"
api_version = "101051"
category = "General"
+++

# SetVerticalAlignment

Sets the vertical alignment of a UI control within its parent container.

## Signature

```lua
SetVerticalAlignment(*[TextAlignment|#TextAlignment]* _align_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| align | [TextAlignment|#TextAlignment] | Determines the vertical alignment of the control within its parent container. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetVerticalAlignment(ALIGN_TOP)
