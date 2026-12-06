+++
title = "HasBlockedCompanion"
api_version = "101051"
category = "General"
+++

# HasBlockedCompanion

Checks whether the player has a blocked companion.

## Signature

```lua
HasBlockedCompanion()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasBlockedCompanion | bool | Returns true if the player has a blocked companion, otherwise false. |

## Example

```lua
if HasBlockedCompanion() then
    print("Companion is blocked.")
end
