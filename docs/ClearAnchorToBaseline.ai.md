+++
title = "ClearAnchorToBaseline"
api_version = "101051"
category = "General"
+++

# ClearAnchorToBaseline

Removes the baseline anchor from a control.

## Signature

```lua
ClearAnchorToBaseline(object toLabel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| toLabel | object | The control from which to remove the baseline anchor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl("MyControl")
local anchorToBaselineControl = GetControl("BaselineControl")
control:ClearAnchorToBaseline(anchorToBaselineControl)
