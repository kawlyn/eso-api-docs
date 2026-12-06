+++
title = "GetArmoryOperationsCooldownRemaining"
api_version = "101051"
category = "General"
+++

# GetArmoryOperationsCooldownRemaining

Returns the remaining cooldown time in milliseconds for armory operations.

## Signature

```lua
GetArmoryOperationsCooldownRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remainingTime | integer | The remaining cooldown time in milliseconds. |

## Example

```lua
local remainingMs = GetArmoryOperationsCooldownRemaining()
local remainingSec = remainingMs / 1000
