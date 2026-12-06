+++
title = "IsKeepTypeClaimable"
api_version = "101051"
category = "General"
+++

# IsKeepTypeClaimable

Checks whether a specified keep type is claimable.

## Signature

```lua
IsKeepTypeClaimable(*[KeepType|#KeepType]* _keepType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepType | KeepType | The keep type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isClaimable | bool | True if the keep type is claimable, otherwise false. |

## Example

```lua
local keepType = KEEP_TYPE_LIGHT
if IsKeepTypeClaimable(keepType) then
    print("Keep type is claimable.")
end
