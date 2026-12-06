+++
title = "GetIsInDisableSelfResurrectInPlaceSubzone"
api_version = "101051"
category = "General"
+++

# GetIsInDisableSelfResurrectInPlaceSubzone

Returns a boolean indicating whether the player is in a subzone where self-resurrecting in place is disabled.

## Signature

```lua
GetIsInDisableSelfResurrectInPlaceSubzone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInDisabledSelfResurrectInPlaceSubzone | bool | True if the player is in a subzone where self-resurrecting in place is disabled. |

## Example

```lua
if GetIsInDisableSelfResurrectInPlaceSubzone() then
    hereButton:SetHidden(true)
else
    hereButton:SetHidden(false)
end
