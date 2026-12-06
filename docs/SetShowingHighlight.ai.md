+++
title = "SetShowingHighlight"
api_version = "101051"
category = "General"
+++

# SetShowingHighlight

Sets whether the highlight is currently showing on the control.

## Signature

```lua
SetShowingHighlight(bool showingHighlight)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| showingHighlight | bool | Determines if the highlight is shown. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isMousedOver = true
self.actionButton:SetShowingHighlight(isMousedOver)
