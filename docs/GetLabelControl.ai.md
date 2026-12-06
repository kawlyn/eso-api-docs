+++
title = "GetLabelControl"
api_version = "101051"
category = "General"
+++

# GetLabelControl

Returns the label control associated with the button.

## Signature

```lua
GetLabelControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| labelControl | object | The label control associated with the button. |

## Example

```lua
local changeCollectibleButtonLabel = self.changeCollectibleButton:GetLabelControl()
changeCollectibleButtonLabel:SetWrapMode(TEXT_WRAP_MODE_ELLIPSIS)
