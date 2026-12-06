+++
title = "EndRestyling"
api_version = "101051"
category = "General"
+++

# EndRestyling

Stops the current restyling process when the restyling window is hidden.

## Signature

```lua
EndRestyling()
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
function ZO_RestyleSheetWindow_Keyboard:OnHidden()
    EndRestyling()
end
