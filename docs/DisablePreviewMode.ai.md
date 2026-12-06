+++
title = "DisablePreviewMode"
api_version = "101051"
category = "General"
+++

# DisablePreviewMode

Disables the item preview mode, typically called when hiding a preview fragment or ending a preview session.

## Signature

```lua
DisablePreviewMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_ItemPreviewFragment:Hide()
    DisablePreviewMode()
    self:OnHidden()
end
