+++
title = "IsPromotionalEventSystemLocked"
api_version = "101051"
category = "General"
+++

# IsPromotionalEventSystemLocked

Checks whether the promotional event system is currently locked.

## Signature

```lua
IsPromotionalEventSystemLocked()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLocked | bool | A boolean value indicating if the system is locked. |

## Example

```lua
if PROMOTIONAL_EVENT_MANAGER:HasActiveCampaign() and not IsPromotionalEventSystemLocked() then
    self:RefreshList()
end
