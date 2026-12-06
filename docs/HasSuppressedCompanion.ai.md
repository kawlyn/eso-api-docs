+++
title = "HasSuppressedCompanion"
api_version = "101051"
category = "General"
+++

# HasSuppressedCompanion

Checks whether the companion is currently suppressed.

## Signature

```lua
HasSuppressedCompanion()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSuppressedCompanion | bool | Returns true if the companion is suppressed. |

## Example

```lua
if self:IsCategoryType(COLLECTIBLE_CATEGORY_TYPE_COMPANION) and HasSuppressedCompanion() then
    return true
end
